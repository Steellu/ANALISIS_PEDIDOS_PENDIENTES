# src/pages/resumen.py

import streamlit as st

from src.services.analytics import (
    get_kpis,
    peso_por_material,
    peso_por_cliente,
)

from src.dashboard.cards import mostrar_cards

from src.charts.materiales import chart_materiales
from src.charts.clientes import chart_clientes


def render(df):
    """
    Página principal del dashboard.
    """

    st.title("🏭 Análisis de Pedidos Pendientes")

    # KPIs
    kpis = get_kpis(df)
    mostrar_cards(kpis)

    st.divider()

    # Materiales
    materiales = peso_por_material(df)

    st.plotly_chart(
        chart_materiales(materiales),
        use_container_width=True,
    )

    st.divider()

    # Clientes
    clientes = peso_por_cliente(df)

    st.plotly_chart(
        chart_clientes(clientes),
        use_container_width=True,
    )

    st.divider()

    st.subheader("Detalle")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
    )