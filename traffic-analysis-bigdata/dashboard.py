"""
dashboard.py
------------
Dashboard Streamlit temps réel pour visualiser les résultats du pipeline trafic.
Lit les fichiers Parquet produits par spark_streaming.py et affiche :
  - Carte des points de mesure
  - Indicateurs clés (vitesse, débit, alertes)
  - Graphiques d'évolution par segment

Prérequis:
    pip install streamlit pandas pyarrow plotly

Lancement:
    streamlit run dashboard.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
import time

OUTPUT_PATH = "output/streaming_results"
REFRESH_INTERVAL = 10  # secondes

# ─── Config page ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Dashboard Trafic Paris — Temps Réel",
    page_icon="🚦",
    layout="wide",
)

# ─── Chargement des données ───────────────────────────────────────────────────
@st.cache_data(ttl=REFRESH_INTERVAL)
def load_data():
    if not os.path.exists(OUTPUT_PATH):
        return pd.DataFrame()
    try:
        # Collect only non-empty parquet files to avoid 0-byte file crashes
        import glob
        parquet_files = glob.glob(os.path.join(OUTPUT_PATH, "*.parquet"))
        valid_files = [f for f in parquet_files if os.path.getsize(f) > 0]
        if not valid_files:
            return pd.DataFrame()
        df = pd.concat([pd.read_parquet(f) for f in valid_files], ignore_index=True)
        if "window" in df.columns:
            df["window_start"] = df["window"].apply(lambda x: x["start"] if isinstance(x, dict) else x[0])
            df["window_end"]   = df["window"].apply(lambda x: x["end"]   if isinstance(x, dict) else x[1])
        if "processed_at" in df.columns:
            return df.sort_values("processed_at", ascending=False)
        return df
    except Exception as e:
        st.error(f"Erreur de chargement : {e}")
        return pd.DataFrame()

# ─── En-tête ─────────────────────────────────────────────────────────────────
st.title("🚦 Système d'Analyse du Trafic — Paris")
st.caption("Pipeline : JSON → Kafka → Spark Streaming → MLlib → Dashboard")

placeholder = st.empty()

# ─── Boucle de rafraîchissement ───────────────────────────────────────────────
while True:
    df = load_data()

    with placeholder.container():
        if df.empty:
            st.warning(
                "⏳ En attente des données streaming...\n\n"
                "Assurez-vous que `kafka_producer.py` et `spark_streaming.py` tournent."
            )
            time.sleep(REFRESH_INTERVAL)
            continue

        # ── KPIs ───────────────────────────────────────────────────────────
        col1, col2, col3, col4 = st.columns(4)
        total     = len(df)
        bloques   = (df["niveau_congestion"] == "Bloqué").sum()
        alertes   = df["alerte"].sum() if "alerte" in df.columns else 0
        avg_vit   = df["avg_vitesse"].mean() if "avg_vitesse" in df.columns else 0

        col1.metric("📍 Segments analysés", total)
        col2.metric("🔴 Segments Bloqués",  int(bloques))
        col3.metric("⚠️ Alertes actives",   int(alertes))
        col4.metric("🚗 Vitesse moy. (km/h)", f"{avg_vit:.1f}")

        st.divider()

        # ── Répartition congestion ─────────────────────────────────────────
        col_a, col_b = st.columns(2)

        with col_a:
            st.subheader("🗂 Répartition du niveau de congestion")
            if "niveau_congestion" in df.columns:
                counts = df["niveau_congestion"].value_counts().reset_index()
                counts.columns = ["Niveau", "Nombre"]
                color_map = {"Fluide": "#22c55e", "Dense": "#f59e0b", "Bloqué": "#ef4444"}
                fig_pie = px.pie(
                    counts, values="Nombre", names="Niveau",
                    color="Niveau", color_discrete_map=color_map,
                    hole=0.4
                )
                st.plotly_chart(fig_pie, use_container_width=True)

        with col_b:
            st.subheader("📊 Vitesse et Débit par segment (Top 20)")
            top20 = df.head(20)
            if "avg_vitesse" in top20.columns and "avg_debit" in top20.columns:
                fig_bar = go.Figure()
                fig_bar.add_trace(go.Bar(
                    x=top20["libelle"], y=top20["avg_vitesse"],
                    name="Vitesse moy (km/h)", marker_color="#3b82f6"
                ))
                fig_bar.add_trace(go.Bar(
                    x=top20["libelle"], y=top20["avg_debit"],
                    name="Débit moy (veh/h)", marker_color="#a855f7"
                ))
                fig_bar.update_layout(
                    barmode="group", xaxis_tickangle=-45,
                    margin=dict(b=120)
                )
                st.plotly_chart(fig_bar, use_container_width=True)

        st.divider()

        # ── Segments en alerte ─────────────────────────────────────────────
        st.subheader("🚨 Segments en Alerte (Bloqué)")
        alertes_df = df[df["alerte"] == True] if "alerte" in df.columns else pd.DataFrame()
        if alertes_df.empty:
            st.success("✅ Aucun segment en alerte pour le moment.")
        else:
            cols_show = [c for c in ["libelle", "iu_ac", "avg_vitesse", "avg_debit", "nb_mesures", "processed_at"] if c in alertes_df.columns]
            st.dataframe(alertes_df[cols_show], use_container_width=True)

        # ── Données brutes ─────────────────────────────────────────────────
        with st.expander("📄 Données brutes complètes"):
            st.dataframe(df, use_container_width=True)

        st.caption(f"🔄 Dernière mise à jour : {pd.Timestamp.now().strftime('%H:%M:%S')} | Rafraîchissement toutes les {REFRESH_INTERVAL}s")

    time.sleep(REFRESH_INTERVAL)
