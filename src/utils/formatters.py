# src/utils/formatters.py

from config import TONELADA


def format_kg(valor):
    """
    Devuelve un texto en kilogramos.
    """

    return f"{valor:,.2f} kg"


def format_ton(valor):
    """
    Convierte kg a toneladas.
    """

    toneladas = valor / TONELADA

    return f"{toneladas:,.2f} t"


def format_number(valor):
    """
    Formato numérico general.
    """

    return f"{valor:,.0f}"