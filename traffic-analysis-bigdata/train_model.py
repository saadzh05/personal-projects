"""
train_model.py
--------------
Entraînement OFFLINE d'un modèle de classification du trafic.
Utilise scikit-learn (RandomForestClassifier) — pas besoin de Java/Spark.

Le modèle entraîné est sauvegardé et peut être chargé par le pipeline streaming.

Prérequis:
    pip install pandas scikit-learn numpy ijson joblib

Lancement:
    python train_model.py
"""

import ijson
import json
import os
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import (
    accuracy_score, f1_score,
    classification_report, confusion_matrix
)
import joblib

# ==================== CONFIGURATION ====================
JSON_FILE    = "local_merged_data_01_04.json"
MODEL_DIR    = "traffic_model"
MAX_RECORDS  = 200_000   # 200k lignes = rapide + représentatif
# =======================================================


def load_sample(json_file, max_records):
    """Charge un échantillon du fichier JSON avec ijson (streaming)."""
    print(f"[Training] Chargement de {max_records:,} enregistrements depuis {json_file}...")
    rows = []
    count = 0
    with open(json_file, "r", encoding="latin-1") as f:
        for item in ijson.items(f, "item"):
            try:
                q = item.get("q")
                k = item.get("k")
                etat = item.get("etat_trafic")
                if q is not None and k is not None and etat is not None:
                    rows.append({
                        "q": float(q),
                        "k": float(k),
                        "etat_trafic": str(etat)
                    })
                    count += 1
                    if count >= max_records:
                        break
            except (ValueError, TypeError):
                continue
    print(f"[Training] {len(rows):,} enregistrements valides chargés (q et k non-nuls).")
    return pd.DataFrame(rows)


def main():
    # ── 1. Chargement ──────────────────────────────────────────────────────────
    df = load_sample(JSON_FILE, MAX_RECORDS)

    if df.empty:
        print("[ERREUR] Aucune donnée chargée. Vérifiez le chemin du fichier JSON.")
        return

    # ── 2. Distribution des classes ────────────────────────────────────────────
    print("\n[Training] Distribution des classes :")
    dist = df["etat_trafic"].value_counts()
    for etat, cnt in dist.items():
        pct = cnt / len(df) * 100
        print(f"   {etat:<15} {cnt:>8,}  ({pct:5.1f}%)")

    # ── 3. Préparation des features ────────────────────────────────────────────
    X = df[["q", "k"]].values
    le = LabelEncoder()
    y = le.fit_transform(df["etat_trafic"])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"\n[Training] Entraînement sur {len(X_train):,} | Test sur {len(X_test):,}")

    # ── 4. Entraînement RandomForest ───────────────────────────────────────────
    print("[Training] Entraînement du modèle RandomForest...")
    model = RandomForestClassifier(
        n_estimators=50,
        max_depth=6,
        random_state=42,
        n_jobs=-1       # utilise tous les cœurs CPU
    )
    model.fit(X_train, y_train)
    print("[Training] Modèle entraîné.")

    # ── 5. Évaluation ──────────────────────────────────────────────────────────
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    f1  = f1_score(y_test, y_pred, average="weighted")

    print(f"\n[Training] ══════════════════════════════════")
    print(f"[Training]  Accuracy  : {acc:.4f}  ({acc*100:.2f}%)")
    print(f"[Training]  F1-Score  : {f1:.4f}  (weighted)")
    print(f"[Training] ══════════════════════════════════")

    print("\n[Training] Rapport de classification :")
    print(classification_report(
        y_test, y_pred,
        target_names=le.classes_
    ))

    print("[Training] Matrice de confusion :")
    cm = confusion_matrix(y_test, y_pred)
    cm_df = pd.DataFrame(
        cm,
        index=[f"Réel: {c}"    for c in le.classes_],
        columns=[f"Prédit: {c}" for c in le.classes_]
    )
    print(cm_df.to_string())

    # ── 6. Sauvegarde ──────────────────────────────────────────────────────────
    os.makedirs(MODEL_DIR, exist_ok=True)
    joblib.dump(model, os.path.join(MODEL_DIR, "rf_model.pkl"))
    joblib.dump(le,    os.path.join(MODEL_DIR, "label_encoder.pkl"))

    # Sauvegarder aussi les métriques dans un fichier JSON
    metrics = {
        "accuracy": round(acc, 4),
        "f1_score": round(f1, 4),
        "n_train":  int(len(X_train)),
        "n_test":   int(len(X_test)),
        "classes":  list(le.classes_),
        "n_estimators": 50,
        "max_depth": 6
    }
    with open(os.path.join(MODEL_DIR, "metrics.json"), "w") as mf:
        json.dump(metrics, mf, indent=2)

    print(f"\n[Training] Modèle sauvegardé dans : {MODEL_DIR}/")
    print(f"[Training]   → rf_model.pkl")
    print(f"[Training]   → label_encoder.pkl")
    print(f"[Training]   → metrics.json")
    print("[Training] Terminé avec succès !")


if __name__ == "__main__":
    main()
