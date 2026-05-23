# Note de Valorisation Médiatique

**Projet :** Visualisation du Budget de l'État Marocain 2026  
**Auteur :** Saad Zahrane  
**Module :** M206 — Initiation aux outils de visualisation de données  

---

## 1. Pourquoi cette visualisation est pertinente pour le public

Chaque année, le gouvernement marocain publie le Projet de Loi de Finances — un document de plusieurs centaines de pages, écrit dans un langage technocratique et rempli de tableaux chiffrés. Ce document est techniquement public, mais en pratique illisible pour la grande majorité des citoyens.

Pourtant, les questions qu'il soulève sont fondamentales et concernent tout le monde :
- Combien l'État collecte-t-il en impôts ?
- Combien emprunte-t-il ?
- Quel ministère reçoit le plus d'argent ?
- L'éducation est-elle vraiment prioritaire ?
- Où vont les 527 milliards de dirhams du budget 2026 ?

**La visualisation de données permet de répondre à ces questions en quelques secondes**, sans avoir besoin d'une formation en économie. C'est exactement ce à quoi servent le Sankey et le Treemap produits dans ce projet.

Dans un contexte où la transparence budgétaire est de plus en plus attendue par les citoyens et les organismes internationaux (FMI, Banque mondiale, etc.), ce type d'outil contribue à rendre les institutions publiques plus lisibles et plus responsables.

---

## 2. Comment ces visualisations peuvent être utilisées par les médias

### 2.1 Médias en ligne (articles de fond)

Les graphiques sont interactifs (zoom, hover, filtres). Ils peuvent être intégrés directement dans des articles en ligne via un simple `<iframe>` ou en exportant les figures en HTML autonome.

**Format recommandé :** HTML interactif Plotly, intégrable dans n'importe quel CMS moderne.

**Exemples de médias cibles :** TelQuel, L'Économiste, le360, Médias24, Hespress Français.

**Type d'articles envisageables :**
- "PLF 2026 : d'où vient et où va l'argent de l'État ?" (article de vulgarisation budgétaire)
- "Budget 2026 : l'Éducation reste le premier poste de dépenses" (angle sectoriel)
- "Le Maroc emprunte 106 milliards pour boucler son budget 2026" (angle déficit)

### 2.2 Presse écrite et magazines

Les graphiques peuvent être exportés en image haute résolution (PNG, SVG) pour publication print. Le Treemap en particulier se prête très bien à une publication en pleine page, avec ses blocs colorés et ses proportions immédiatement lisibles.

**Format recommandé :** SVG ou PNG à 300 dpi minimum.

### 2.3 Réseaux sociaux

Le Treemap peut être décliné en version simplifiée (5 secteurs uniquement, sans les ministères individuels) pour publication sur Instagram ou LinkedIn. Le format carré et les couleurs vives le rendent naturellement adapté aux formats visuels des réseaux.

**Format recommandé :** PNG 1080×1080, texte intégré dans l'image.

### 2.4 Rapports institutionnels et supports pédagogiques

Ces visualisations peuvent être utilisées dans des rapports de think tanks, des présentations universitaires, ou des supports de formation en économie publique — avec citation des sources officielles.

---

## 3. Messages clés à retenir

Voici les cinq messages principaux que les visualisations permettent de communiquer immédiatement :

### 💰 Message 1 — "L'impôt finance 80% du budget"
Sur chaque 100 DH dépensés par l'État marocain en 2026, 80 DH viennent de l'impôt (direct et indirect). Les 20 DH restants sont empruntés.

### 📚 Message 2 — "L'Éducation, c'est le premier poste budgétaire"
Le ministère de l'Éducation Nationale reçoit à lui seul 104,4 milliards de dirhams — plus que la Défense, plus que l'Intérieur, plus que la Santé. Le Maroc a clairement fait le choix de l'éducation comme priorité budgétaire.

### 🏥 Message 3 — "Le secteur social capte un tiers des dépenses"
En regroupant l'Éducation, la Santé, la Solidarité et la Jeunesse-Culture, le secteur social représente 33% des dépenses ministérielles — le signal d'un budget aligné sur les priorités du chantier de l'État social.

### 📈 Message 4 — "Les recettes fiscales progressent fortement"
+17,7% pour les impôts directs, +15% pour la TVA. La croissance économique se traduit dans les recettes fiscales, ce qui permet de financer davantage de dépenses sans augmenter les taux d'imposition.

### ⚠️ Message 5 — "Le déficit reste important"
106 milliards de dirhams empruntés en 2026. C'est de la dette qui sera remboursée par les générations futures. La question de la soutenabilité budgétaire est réelle.

---

## 4. Potentiel médiatique et recommandations

Le moment idéal pour publier ces visualisations est **lors du débat budgétaire au Parlement** (octobre-novembre de chaque année) ou **lors de la publication de la Loi de Finances définitive** (décembre). C'est à ce moment que le grand public est le plus réceptif aux informations sur le budget.

Le projet peut être réutilisé et mis à jour chaque année avec les nouvelles données budgétaires, en changeant simplement les fichiers CSV sources — le pipeline et le dashboard restent identiques.

**Une piste intéressante :** proposer ce dashboard comme outil de référence à des associations citoyennes ou des think tanks marocains (ex. Policy Center for the New South, Conseil Économique et Social) qui publient régulièrement des analyses budgétaires.

---

## 5. Justification des choix techniques

**Pourquoi Python + React plutôt que Flourish ou Datawrapper ?**

Les outils no-code comme Flourish ou Datawrapper sont rapides à prendre en main mais limitent la personnalisation et dépendent d'abonnements payants pour les fonctionnalités avancées.

Le choix d'un pipeline Python (Plotly) + dashboard React offre :
- **Reproductibilité totale** : une commande suffit pour tout régénérer
- **Données traçables** : chaque chiffre est lié à sa page source dans les PDFs officiels
- **Personnalisation complète** : mise en page, couleurs, textes éditoriaux
- **Indépendance** : aucune dépendance à un service tiers, le code est open source
- **Qualité professionnelle** : comparable à une production de newsroom data journalisme

Les limites de ce choix : la complexité technique est plus élevée, et la maintenance du pipeline demande des compétences en Python. C'est un compromis acceptable pour un projet académique ou une petite équipe.
