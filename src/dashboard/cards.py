# src/dashboard/cards.py

import streamlit as st

from src.utils.formatters import (
    format_number,
    format_ton,
)


def mostrar_cards(kpis):
    """
    Muestra las tarjetas principales.
    """

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric(
        "Peso pendiente",
        format_ton(kpis["peso_total"])
    )

    c2.metric(
        "Piezas pendientes",
        format_number(kpis["cantidad_pendiente"])
    )

    c3.metric(
        "Clientes",
        format_number(kpis["clientes"])
    )

    c4.metric(
        "Órdenes",
        format_number(kpis["ordenes"])
    )

    c5.metric(
        "Productos",
        format_number(kpis["productos"])
    )