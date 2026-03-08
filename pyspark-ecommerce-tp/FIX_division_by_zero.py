# ⚠️ CORRECTION EXERCICE 2: Gestion de la division par zéro
# Remplacez le code de l'EXERCICE 2 par celui-ci

# Créer une table avec analyse complète des produits
product_analysis = df_clean.groupBy("product_id", "brand", "category_code").agg(
    # Nombre de vues
    sum(when(col("event_type") == "view", 1).otherwise(0)).alias("total_views"),
    
    # Nombre d'ajouts au panier
    sum(when(col("event_type") == "cart", 1).otherwise(0)).alias("total_cart"),
    
    # Nombre d'achats
    sum(when(col("event_type") == "purchase", 1).otherwise(0)).alias("total_purchases"),
    
    # Prix moyen
    avg("price").alias("avg_price"),
    
    # Utilisateurs uniques
    count_distinct("user_id").alias("unique_users")
)

# Calculer les taux de conversion (AVEC PROTECTION DIVISION PAR ZÉRO)
product_analysis = product_analysis.withColumn(
    "conversion_rate",
    when(col("total_views") > 0, (col("total_purchases") / col("total_views")) * 100).otherwise(0)
).withColumn(
    "cart_rate",
    when(col("total_views") > 0, (col("total_cart") / col("total_views")) * 100).otherwise(0)
).withColumn(
    "cart_to_purchase_rate",
    when(col("total_cart") > 0, (col("total_purchases") / col("total_cart")) * 100).otherwise(0)
)

# Classifier les produits par performance
product_analysis = product_analysis.withColumn(
    "performance_class",
    when(col("conversion_rate") >= 5, "Star")
    .when(col("conversion_rate") >= 3, "Good")
    .when(col("total_views") >= 50, "Potential")
    .when(col("total_views") < 50, "New")
    .otherwise("Low_Conversion")
)

# Afficher les résultats
print("=== Analyse complète des produits ===")
product_analysis.orderBy(col("total_views").desc()).show(20, truncate=False)

print("\n=== Top 10 produits par taux de conversion (min 50 vues) ===")
product_analysis.filter(col("total_views") >= 50) \
    .orderBy(col("conversion_rate").desc()) \
    .limit(10) \
    .show(truncate=False)

print("\n=== Distribution par classe de performance ===")
product_analysis.groupBy("performance_class").count().show()
