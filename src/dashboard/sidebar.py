# src/dashboard/sidebar.py

import streamlit as st


def render_sidebar(df):
    """
    Renderiza la barra lateral y devuelve los filtros seleccionados.
    """

    st.sidebar.header("Filtros")

    clientes = ["Todos"] + sorted(df["cliente"].dropna().unique().tolist())

    materiales = ["Todos"] + sorted(df["material"].dropna().unique().tolist())

    cliente = st.sidebar.selectbox(
        "Cliente",
        clientes
    )

    material = st.sidebar.selectbox(
        "Material",
        materiales
    )

    return {
        "cliente": cliente,
        "material": material,
    }