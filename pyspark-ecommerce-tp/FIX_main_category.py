# ⚠️ CORRECTION: Code complet de nettoyage avec main_category
# Ce code doit être exécuté dans la PARTIE 3 du notebook

# Nettoyage des données
df_clean = df.filter(
    (col("product_id").isNotNull()) &
    (col("user_id").isNotNull()) &
    (col("price") > 0)
)

# Extraire les features temporelles
df_clean = df_clean.withColumn("hour", hour("event_time")) \
                   .withColumn("day_of_week", dayofweek("event_time")) \
                   .withColumn("day", dayofmonth("event_time")) \
                   .withColumn("month", month("event_time"))

# ⚠️ IMPORTANT: Créer la colonne main_category
# Cette ligne était manquante dans votre exécution!
df_clean = df_clean.withColumn(
    "main_category",
    split(col("category_code"), "\\.").getItem(0)
)

print(f"Données nettoyées: {df_clean.count():,} lignes")
df_clean.show(5)

# Vérifier que main_category existe
print("\n✅ Colonnes disponibles dans df_clean:")
print(df_clean.columns)
