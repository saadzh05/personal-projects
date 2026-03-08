# 📋 ORDRE D'EXÉCUTION DU NOTEBOOK PYSPARK

## ⚠️ IMPORTANT: Vous devez exécuter les cellules dans l'ordre!

### ❌ ERREUR RENCONTRÉE
```
NameError: name 'df_clean' is not defined
```

### ✅ SOLUTION: Exécuter les cellules dans cet ordre

---

## 📝 ORDRE D'EXÉCUTION OBLIGATOIRE

### **PARTIE 1: Configuration de l'environnement**
1. ✅ Installer PySpark et dépendances
2. ✅ Vérifier le GPU T4
3. ✅ Imports des bibliothèques
4. ✅ Créer la session Spark
5. ✅ Télécharger le dataset Kaggle

### **PARTIE 2: Chargement et exploration**
6. ✅ Définir le schéma et charger les données → Crée `df`
7. ✅ Explorer le schéma
8. ✅ Aperçu des données
9. ✅ Statistiques descriptives
10. ✅ Vérifier les valeurs manquantes

### **PARTIE 3: Nettoyage et transformation** ⚠️ CRITIQUE!
11. ✅ **Nettoyage des données** → **Crée `df_clean`** (OBLIGATOIRE!)
    ```python
    df_clean = df.filter(
        (col("product_id").isNotNull()) &
        (col("user_id").isNotNull()) &
        (col("price") > 0)
    )
    # Ajoute les colonnes: hour, day_of_week, day, month, main_category
    ```

12. ✅ Feature Engineering - Métriques utilisateur

### **PARTIE 4: Analyses avancées**
13. 📝 **EXERCICE 1**: Analyse exploratoire (utilise `df_clean`)
14. 📝 **EXERCICE 2**: Transformation avancée (utilise `df_clean`)

### **PARTIE 5: Segmentation et ML**
15. 📝 **EXERCICE 3**: Segmentation RFM → Crée `rfm_segments`
16. 📝 **EXERCICE 4**: Clustering K-Means → Crée `clustered_users`
17. 📝 **EXERCICE 5**: Système de recommandation ALS → Crée `user_recs`

### **PARTIE 6: Optimisation**
18. ✅ Benchmark de performance

### **PARTIE 7: Dashboard**
19. ✅ Métriques clés
20. ✅ Visualisations
21. 📝 **EXERCICE 6**: Dashboard complet (utilise `df_clean`, `rfm_segments`, `clustered_users`, `user_recs`)

### **CONCLUSION**
22. ✅ Statistiques finales
23. ✅ Nettoyage cache
24. ✅ Arrêt Spark

---

## 🔴 DÉPENDANCES CRITIQUES

### Pour EXERCICE 1 & 2:
- **Requis**: `df_clean` (créé à la PARTIE 3, cellule 11)

### Pour EXERCICE 3 (RFM):
- **Requis**: `df_clean`
- **Crée**: `rfm_segments`

### Pour EXERCICE 4 (K-Means):
- **Requis**: `df_clean`
- **Crée**: `clustered_users`

### Pour EXERCICE 5 (ALS):
- **Requis**: `df_clean`
- **Crée**: `user_recs`, `als_model`

### Pour EXERCICE 6 (Dashboard):
- **Requis**: `df_clean`, `rfm_segments`, `clustered_users`, `user_recs`

---

## 🚀 COMMENT CORRIGER L'ERREUR

### Option 1: Exécuter toutes les cellules avant
1. Dans Google Colab: **Runtime → Run all** (ou Ctrl+F9)
2. Attendre que toutes les cellules s'exécutent
3. Puis exécuter vos exercices

### Option 2: Exécuter cellule par cellule
1. Commencer par la **PARTIE 1** (cellules 1-5)
2. Continuer avec **PARTIE 2** (cellules 6-10)
3. **IMPORTANT**: Exécuter la **PARTIE 3, cellule 11** qui crée `df_clean`
4. Maintenant vous pouvez exécuter les EXERCICES 1-6

---

## 📌 VÉRIFICATION RAPIDE

Pour vérifier si `df_clean` existe, exécutez dans une cellule:

```python
# Vérifier si df_clean existe
try:
    print(f"✅ df_clean existe avec {df_clean.count():,} lignes")
    print(f"✅ Colonnes: {df_clean.columns}")
except NameError:
    print("❌ df_clean n'existe pas encore!")
    print("👉 Exécutez d'abord la cellule de nettoyage (PARTIE 3)")
```

---

## 💡 ASTUCE

Dans Google Colab, vous pouvez voir quelles cellules ont été exécutées:
- ✅ Cellule avec numéro `[1]`, `[2]`, etc. = Exécutée
- ⭕ Cellule sans numéro = Pas encore exécutée

Assurez-vous que toutes les cellules avant vos exercices ont un numéro!

---

## 📞 BESOIN D'AIDE?

Si vous voyez toujours l'erreur après avoir exécuté la cellule de nettoyage:
1. Redémarrez le runtime: **Runtime → Restart runtime**
2. Exécutez **Runtime → Run all**
3. Attendez la fin complète de l'exécution
