# Morocco Budget Insights 2026

Projet académique — M206 · Initiation aux outils de visualisation de données

---

## C'est quoi ce projet ?

Ce projet analyse les données du **Projet de Loi de Finances 2026 du Maroc** et les visualise sous forme de deux graphiques interactifs : un **diagramme de Sankey** (pour les flux budgétaires) et un **Treemap** (pour la répartition des dépenses par secteur).

L'idée, c'est de rendre le budget de l'État compréhensible pour tout le monde — pas juste les économistes. En gros, répondre à la question : *"où va l'argent public ?"*

Les deux visualisations finales sont pensées pour être utilisables par des médias économiques marocains (TelQuel, L'Économiste, etc.).

---

## Ce que ça fait concrètement

| Visualisation | Description |
|---|---|
| **Sankey** | Montre le chemin de l'argent : recettes → budget global → dépenses. 421,33 MMDH de recettes + 106,32 MMDH d'emprunts → 527,65 MMDH dépensés. |
| **Treemap** | Montre la répartition par secteur : pour chaque 100 DH que l'État dépense, combien vont à l'Éducation ? à la Défense ? à la Santé ? etc. |

---

## Stack technique utilisée

**Pipeline Python (traitement des données) :**
- Python 3.11
- pandas 2.2 (nettoyage et transformation)
- pdfplumber 0.11 (extraction depuis les PDF officiels)
- Plotly 5.22 (génération des graphiques)

**Dashboard React (interface web) :**
- React 18 + Vite 5
- Tailwind CSS 3
- react-plotly.js (affichage des graphiques Plotly dans React)
- React Router 6

**Orchestration :**
- Docker Compose (pour lancer le tout en une commande)

---

## Architecture du projet

```
data/raw/*.pdf        →  scripts/01_extract.py  →  data/clean/*.csv
data/clean/*.csv      →  scripts/02_clean.py    →  budget_canonical.csv
data/clean/*.csv      →  scripts/03_model.py    →  data/models/sankey_data.json + treemap_data.json
data/models/*.json    →  scripts/04_sankey.py   →  aperçu HTML
data/models/*.json    →  scripts/05_treemap.py  →  aperçu HTML
data/models/*.json    →  dashboard/             →  interface React (localhost:5173)
```

Chaque étape s'appuie sur la précédente. Si une étape plante, les suivantes ne tournent pas.

---

## Comment lancer le projet

### Option 1 — Docker (recommandé, ça marche du premier coup)

```bash
git clone <url-du-repo>
cd morroco_budget_insights
cp .env.example .env
docker compose up
```

Ensuite ouvrir http://localhost:5173 dans le navigateur.

Le build complet prend environ 1 minute la première fois. Les fois suivantes c'est beaucoup plus rapide grâce au cache Docker.

### Option 2 — Environnement local (Python + Node)

Pour Python :
```bash
pip install -r requirements.txt
python scripts/02_clean.py
python scripts/03_model.py
python scripts/04_sankey.py
python scripts/05_treemap.py
```

Pour le dashboard React :
```bash
cd dashboard
npm install
npm run dev
```

### Remarque sur les fichiers PDF

Les PDFs officiels (≈10 MB) ne sont **pas** inclus dans le repo (trop lourds). Le pipeline peut tourner directement depuis les CSVs nettoyés qui, eux, sont commités dans `data/clean/`.

Si vous voulez re-extraire depuis les PDFs originaux, téléchargez :
- `Note-presentation_Fr.pdf`
- `BCPLF2026.pdf`
- `SLF-23 Fr-2025.pdf`

...et placez-les dans `data/raw/` avant de lancer `scripts/01_extract.py`.

---

## Sources de données

Toutes les données viennent de sources officielles :

| Document | Référence | Ce qu'on en extrait |
|---|---|---|
| Note de présentation PLF 2026 (MEF) | p.29, p.163-164 | Recettes + dépenses ministérielles 2026 |
| Bulletin de la Cour des Comptes (BCPLF2026) | p.14 | Chiffres clés : 421,33 et 527,65 MMDH |
| Lois de Finances 2024–2025 (SLF-23) | p.19-23 | Comparatif historique |

---

## Vérifications automatiques

Le pipeline vérifie automatiquement la cohérence des données à chaque étape :

| Indicateur | Valeur attendue | Tolérance |
|---|---|---|
| Total recettes ordinaires PLF 2026 | 421,33 MMDH | ±0,5 MMDH |
| Total dépenses Budget Général | 527,65 MMDH | ancrage strict |
| Nombre de ministères | 39 | exact |
| Conservation Sankey | Σ entrées ≈ Σ sorties | ε ≤ 0,1 MMDH |
| Conservation Treemap | Σ feuilles = racine | ε ≤ 0,1 MMDH |

Si un de ces invariants est violé, le script s'arrête avec un code d'erreur. Ça évite de produire des visualisations avec des chiffres incohérents.

---

## Classification sectorielle

Les 39 ministères sont regroupés en 5 secteurs :

| Secteur | Ministères inclus |
|---|---|
| **Social** | Éducation, Santé, Solidarité, Jeunesse, Culture, Inclusion économique |
| **Souveraineté** | Défense, Intérieur, Justice, Affaires Étrangères, Habous, Cour Royale |
| **Économique** | Économie/Finances, Industrie, Commerce, Tourisme, Agriculture, Pêche |
| **Infra** | Équipement-Eau, Transport, Habitat, Transition énergétique et numérique |
| **Autre** | SGG, HCP, Instances de contrôle, Dépenses imprévues |

Le matching se fait après normalisation des noms (majuscules, suppression des accents) pour éviter les problèmes liés aux variations d'orthographe dans les PDFs officiels.

---

## Structure du repo

```
.
├── scripts/
│   ├── 01_extract.py       # Extraction des données depuis les PDFs
│   ├── 02_clean.py         # Nettoyage et consolidation
│   ├── 03_model.py         # Construction des modèles Sankey/Treemap
│   ├── 04_sankey.py        # Figure Plotly Sankey
│   └── 05_treemap.py       # Figure Plotly Treemap
├── dashboard/
│   └── src/
│       ├── pages/          # Overview, Recettes, Dépenses, Méthodologie
│       ├── components/     # Composants réutilisables
│       └── data/           # Textes éditoriaux (narratives.js)
├── data/
│   ├── clean/              # CSVs nettoyés (commités dans le repo)
│   ├── raw/                # PDFs officiels (non commités — trop lourds)
│   └── models/             # JSONs générés par le pipeline (non commités)
├── docker/                 # Dockerfiles et scripts d'entrée
├── docker-compose.yml
├── requirements.txt
├── rapport_analyse.md      # Rapport d'analyse complet (livrable 1)
└── note_valorisation_mediatique.md  # Note média (livrable 4)
```

---

## Livrables du projet

1. **Rapport d'analyse** → `rapport_analyse.md`
2. **Diagramme de Sankey** → généré par `scripts/04_sankey.py`, affiché dans le dashboard
3. **Treemap** → généré par `scripts/05_treemap.py`, affiché dans le dashboard
4. **Dataset structuré** → `data/clean/budget_canonical.csv`
5. **Note de valorisation médiatique** → `note_valorisation_mediatique.md`

---

## Auteur

Projet réalisé par **Saad Zahrane** dans le cadre du module M206 — Initiation aux outils de visualisation de données.

Données : Ministère de l'Économie et des Finances (Maroc), Cour des Comptes — sources publiques officielles.

Code distribué sous licence MIT. Les données budgétaires sont dans le domaine public (documents officiels du gouvernement marocain).
