# Rapport d'Analyse — Budget de l'État Marocain 2026

**Module :** M206 — Initiation aux outils de visualisation de données  
**Auteur :** Saad Zahrane  
**Année académique :** 2025–2026  

---

## 1. Introduction

Ce rapport présente l'analyse des données budgétaires du Maroc pour l'exercice 2026, dans le cadre du Projet de Loi de Finances (PLF 2026). L'objectif est de comprendre et de visualiser la structure des finances publiques marocaines : d'où vient l'argent de l'État, comment il est réparti, et quelle est la logique de redistribution sectorielle.

Le travail s'inscrit dans une démarche de data journalisme : rendre les données économiques accessibles au grand public, pas seulement aux spécialistes du budget.

---

## 2. Sources de données

Toutes les données utilisées proviennent de sources officielles du gouvernement marocain. Aucune donnée n'a été inventée ou estimée sans base documentaire.

### 2.1 Documents consultés

| Source | Année | Lien / Référence |
|---|---|---|
| Note de présentation du PLF 2026 (Ministère de l'Économie et des Finances) | 2025 | MEF, version française — p.29, p.163-164 |
| Bulletin de la Cour des Comptes sur le PLF 2026 (BCPLF2026) | 2025 | Cour des Comptes — p.14 |
| Synthèse des Lois de Finances 2024 et 2025 (SLF-23) | 2024 | MEF — p.19-23 |

### 2.2 Types de données collectées

**Recettes de l'État :**
- Impôts directs : Impôt sur le Revenu (IR), Impôt sur les Sociétés (IS)
- Impôts indirects : Taxe sur la Valeur Ajoutée (TVA), Taxe Intérieure de Consommation (TIC)
- Droits de douane
- Recettes non fiscales (produits des monopoles, participations de l'État, etc.)
- Financements par emprunt (déficit budgétaire)

**Dépenses publiques :**
- Dépenses de fonctionnement (personnel + matériel) par ministère
- Dépenses d'investissement (crédits de paiement + crédits d'engagement) par ministère
- Charges de la dette publique

---

## 3. Méthodologie de traitement

### 3.1 Extraction des données

Les données ont été extraites directement depuis les PDFs officiels à l'aide de la librairie Python `pdfplumber`. Cette approche évite les erreurs de saisie manuelle et garantit la traçabilité des chiffres jusqu'à leur page d'origine.

L'extraction n'est pas toujours simple : les PDF officiels marocains contiennent parfois des tableaux avec des cellules fusionnées, du texte sur plusieurs lignes, ou des caractères parasites (astérisques de notes de bas de page). Ces cas particuliers ont été gérés dans le script `01_extract.py`.

### 3.2 Nettoyage et consolidation

Après extraction, les données brutes ont été nettoyées :
- Uniformisation des unités (tout converti en milliards de dirhams — MMDH)
- Suppression des doublons et des lignes d'en-tête répétées
- Correction des typos introduites par l'OCR (ex. "ADMINISRATION" → "ADMINISTRATION")
- Fusion des deux sources de dépenses ministérielles (la Note de présentation et le Bulletin de la Cour des Comptes donnent des tableaux complémentaires pour les mêmes ministères)

### 3.3 Classification sectorielle

Les 39 ministères ont été regroupés en 5 secteurs pour les visualisations :

| Secteur | Logique de regroupement |
|---|---|
| **Social** | Missions liées au développement humain : éducation, santé, protection sociale |
| **Souveraineté** | Missions régaliennes de l'État : défense, sécurité, justice, diplomatie |
| **Économique** | Ministères de production et de développement économique |
| **Infra** | Infrastructures physiques et transition numérique/énergétique |
| **Autre** | Institutions transversales, instances de contrôle, dépenses imprévues |

La classification a été faite par mots-clés après normalisation des noms de ministères (passage en majuscules, suppression des accents). Des règles spécifiques ont été ajoutées pour les institutions ambiguës (ex. le Haut-Commissariat au Plan est classé "Autre" et non "Économique").

### 3.4 Vérification de cohérence

Pour s'assurer que les données utilisées sont correctes, deux invariants officiels ont été vérifiés :
- **Recettes ordinaires PLF 2026 = 421,33 MMDH** (source : BCPLF2026 p.14, tolérance ±0,5 MMDH)
- **Total dépenses Budget Général = 527,65 MMDH** (même source)

Ces vérifications sont faites automatiquement à chaque étape du pipeline.

---

## 4. Hypothèses et limites

### 4.1 Hypothèses

- Les dépenses d'investissement utilisées sont les **crédits de paiement (CP)** PLF 2026, pas les crédits d'engagement. C'est le montant qui sera réellement décaissé en 2026.
- La classification sectorielle est un choix analytique — d'autres regroupements seraient possibles. Elle est documentée et fixée pour garantir la reproductibilité.
- Les charges de la dette utilisées pour la série historique sont celles de la LF 2025 (pas de série PLF 2026 explicite dans les sources disponibles).

### 4.2 Limites

- Les PDFs officiels ne fournissent pas toujours les mêmes niveaux de détail pour toutes les années. Certaines comparaisons historiques sont donc partielles.
- L'extraction automatique depuis des PDFs, aussi robuste soit-elle, peut rater des données dans des mises en page très atypiques. Les chiffres clés ont toujours été vérifiés manuellement contre les totaux officiels.
- Le budget marocain comprend aussi les **Comptes Spéciaux du Trésor (CST)** et les **Services de l'État Gérés de Manière Autonome (SEGMA)**, qui ne sont pas inclus dans les visualisations principales pour des raisons de lisibilité. Le focus est mis sur le Budget Général.

---

## 5. Analyse économique

### 5.1 Structure des recettes

Le budget 2026 mobilise **527,65 milliards de dirhams (MMDH)** de dépenses. Sur ce montant :
- **421,33 MMDH** proviennent de recettes ordinaires (soit 79,8% du budget)
- **106,32 MMDH** sont couverts par l'emprunt (20,2% du budget)

**Ce que ça veut dire concrètement :** sur chaque 100 DH dépensés par l'État en 2026, environ 80 DH viennent des impôts et taxes, et 20 DH seront empruntés — c'est-à-dire remboursés par les contribuables futurs avec des intérêts.

**Les recettes ordinaires se décomposent ainsi :**
- Impôts directs (IR + IS) : **165,69 MMDH** (+17,7% vs LF 2025) — la forte progression s'explique par la vigueur des bénéfices des entreprises et des revenus salariaux
- Impôts indirects (TVA + TIC) : **167,89 MMDH** (+15,0%) — signe d'une consommation domestique encore dynamique
- Droits de douane : en recul de 13,6%, sous l'effet du démantèlement tarifaire progressif lié aux accords de libre-échange
- Recettes non fiscales : **45,2 MMDH**, dont 27,5 MMDH de dividendes et participations de l'État

**Observation importante :** La fiscalité directe et indirecte représentent à elles seules plus de 63% du budget total. La dépendance aux impôts est très forte, ce qui rend le budget sensible aux cycles économiques.

### 5.2 Structure des dépenses

Les 39 ministères se partagent **527,65 MMDH** (fonctionnement + investissement) :

**Par secteur :**
- **Social (33,4%)** — le secteur le mieux doté, ce qui reflète les engagements du Maroc dans le cadre du chantier de l'État social (Éducation : 104,4 MMDH, Santé : 55,0 MMDH)
- **Souveraineté (28,0%)** — Défense (68,3 MMDH) et Intérieur (54,9 MMDH) constituent les deux postes les plus importants
- **Économique (25,0%)** — dominé par les Charges Communes des Finances (89,5 MMDH), qui regroupent notamment les transferts et les dotations transversales
- **Infra (12,7%)** — l'Équipement et l'Eau concentre 60,6 MMDH, un signal fort pour les grands chantiers d'infrastructure
- **Autre (0,9%)** — institutions de contrôle, dépenses imprévues

**Par type de dépense :**
- Fonctionnement : environ **62%** du total (masse salariale de la fonction publique + dépenses de matériel)
- Investissement : environ **38%** — un ratio relativement favorable comparé aux standards régionaux

### 5.3 Principaux déséquilibres identifiés

1. **Le déficit budgétaire est structurel.** Avec 106,32 MMDH d'emprunts, le Maroc dépense 20% de plus que ce qu'il encaisse. La trajectoire de réduction du déficit est un enjeu majeur pour la soutenabilité des finances publiques.

2. **La masse salariale pèse lourd.** Les dépenses de personnel représentent la majorité du budget de fonctionnement. Cela laisse peu de marge pour augmenter les dépenses d'investissement sans alourdir la dette.

3. **La concentration sectorielle est forte.** L'Éducation seule représente près de 20% du budget ministériel. C'est un choix politique fort, mais qui laisse relativement peu de marge pour d'autres secteurs comme la santé ou l'agriculture.

---

## 6. Interprétation des visualisations

### 6.1 Diagramme de Sankey

Le Sankey permet de visualiser **les flux budgétaires** de gauche à droite : les sources de revenus (à gauche) alimentent le Budget Général (au centre), qui redistribue ensuite vers les types de dépenses (à droite).

Ce qu'on voit immédiatement : la TVA et l'IS sont les deux plus gros tuyaux côté recettes. Côté dépenses, le Fonctionnement (62%) est nettement plus épais que l'Investissement (38%). Le tuyau "Emprunts" rappelle visuellement que le budget n'est pas équilibré.

**Ce que ce graphique permet :** comprendre en quelques secondes la logique globale du budget, sans avoir besoin de lire un rapport de 200 pages.

### 6.2 Treemap des dépenses sectorielles

Le Treemap répond à la question : *"Pour chaque 100 DH que l'État dépense, combien vont à chaque secteur ?"*

La taille de chaque rectangle est proportionnelle à la dépense. Le secteur Social occupe clairement le plus grand espace, suivi de la Souveraineté. À l'intérieur de chaque secteur, on peut voir quels ministères pèsent le plus.

**Ce que ce graphique permet :** identifier immédiatement les priorités budgétaires de l'État et les comparer entre secteurs et entre ministères.

---

## 7. Conclusion

L'analyse du PLF 2026 révèle un budget marocain en progression (+14,2% de recettes vs 2025), porté par une fiscalité dynamique, mais toujours dépendant de l'emprunt pour boucler ses comptes. Le secteur social reste clairement la priorité budgétaire, avec près d'un tiers des dépenses ministérielles, conformément aux orientations du gouvernement sur le chantier de l'État social.

Les visualisations produites — Sankey et Treemap — permettent de rendre ces données accessibles à un public non expert et constituent une base utile pour des contenus journalistiques ou pédagogiques.

---

## 8. Références

- Ministère de l'Économie et des Finances (2025). *Note de présentation du Projet de Loi de Finances 2026*. Rabat : MEF. [https://www.finances.gov.ma](https://www.finances.gov.ma)
- Cour des Comptes du Maroc (2025). *Bulletin sur le PLF 2026 (BCPLF2026)*. Rabat : Cour des Comptes.
- Ministère de l'Économie et des Finances (2024). *Synthèse des Lois de Finances 2024–2025 (SLF-23)*. Rabat : MEF.
