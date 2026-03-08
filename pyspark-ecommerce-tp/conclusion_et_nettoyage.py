# ============================================================================
# CONCLUSION ET NETTOYAGE - Code à ajouter à la fin du notebook
# ============================================================================

# ============================================================================
# CELLULE 1: Résumé du projet (Markdown)
# ============================================================================
"""
### 🎓 Résumé du projet

Dans ce TP, nous avons réalisé une analyse complète Big Data d'un dataset e-commerce avec PySpark:

#### 📊 Analyses réalisées:
1. **Exploration des données** - Statistiques descriptives et analyse exploratoire
2. **Nettoyage et transformation** - Feature engineering et métriques utilisateur
3. **Segmentation RFM** - Classification des clients (Champions, Loyal, At Risk, Lost)
4. **Clustering K-Means** - Segmentation non supervisée des utilisateurs
5. **Système de recommandation ALS** - Recommandations personnalisées
6. **Optimisation Spark** - Amélioration des performances avec cache et repartitionnement
7. **Dashboard analytique** - Visualisations et KPIs business

#### 🔑 Compétences acquises:
- Manipulation de données massives avec PySpark
- Transformations distribuées et agrégations complexes
- Machine Learning distribué (MLlib)
- Optimisation des performances Spark
- Analyse business et data science appliquée

#### 💡 Insights business:
- Identification des produits et catégories les plus performants
- Compréhension du comportement client et du funnel de conversion
- Segmentation pour le marketing ciblé
- Détection des clients à risque de churn
- Recommandations personnalisées pour augmenter les ventes
"""

# ============================================================================
# CELLULE 2: Statistiques finales
# ============================================================================

# Statistiques finales du traitement
print("="*80)
print(" "*25 + "STATISTIQUES FINALES DU PROJET")
print("="*80)

print("\n📈 DONNÉES TRAITÉES:")
print(f"  • Lignes totales analysées: {df_clean.count():,}")
print(f"  • Utilisateurs uniques: {df_clean.select('user_id').distinct().count():,}")
print(f"  • Produits uniques: {df_clean.select('product_id').distinct().count():,}")
print(f"  • Catégories principales: {df_clean.select('main_category').distinct().count():,}")

print("\n🎯 MODÈLES CRÉÉS:")
print("  ✓ Segmentation RFM (5 segments clients)")
print("  ✓ Clustering K-Means (4 clusters utilisateurs)")
print("  ✓ Système de recommandation ALS")

print("\n💰 MÉTRIQUES BUSINESS:")
print(f"  • Revenue total: ${total_revenue:,.2f}")
print(f"  • Taux de conversion: {conversion_rate:.2f}%")
print(f"  • Panier moyen: ${aov:.2f}")

print("\n" + "="*80)
print("✅ Projet terminé avec succès!")
print("="*80)

# ============================================================================
# CELLULE 3: Nettoyage de la mémoire cache
# ============================================================================

# Libérer la mémoire cache
print("🧹 Nettoyage de la mémoire cache...")

# Unpersist les DataFrames mis en cache
if 'df' in locals():
    df.unpersist()
    print("  ✓ DataFrame 'df' libéré")

if 'df_clean' in locals():
    df_clean.unpersist()
    print("  ✓ DataFrame 'df_clean' libéré")

print("\n✅ Cache nettoyé avec succès!")

# ============================================================================
# CELLULE 4: Arrêt de la session Spark
# ============================================================================

# Arrêter la session Spark proprement
print("🛑 Arrêt de la session Spark...")

spark.stop()

print("\n✅ Session Spark arrêtée avec succès!")
print("\n" + "="*80)
print("Merci d'avoir utilisé ce notebook PySpark Big Data E-commerce!")
print("="*80)
