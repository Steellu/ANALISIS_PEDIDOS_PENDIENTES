# src/data/transform.py

import pandas as pd

from src.utils.constants import (
    COLUMN_MAPPING,
    COL_PENDIENTE,
    COL_PESO_PENDIENTE,
)


def transform_data(df):
    """
    Limpia y transforma el DataFrame para el análisis.
    """

    # Copia para no modificar el original
    df = df.copy()

    # Renombrar columnas
    df.rename(columns=COLUMN_MAPPING, inplace=True)

    # -----------------------------
    # Conversión de fechas
    # -----------------------------
    df["fecha_confirmacion"] = pd.to_datetime(
        df["fecha_confirmacion"],
        errors="coerce"
    )

    df["fecha_entrega"] = pd.to_datetime(
        df["fecha_entrega"],
        errors="coerce"
    )

    # -----------------------------
    # Conversión de números
    # -----------------------------
    columnas_numericas = [
        "cantidad",
        "entregado",
        "peso_unitario",
        "precio_unitario",
    ]

    for columna in columnas_numericas:
        df[columna] = pd.to_numeric(
            df[columna],
            errors="coerce"
        ).fillna(0)

    # -----------------------------
    # Pendiente
    # -----------------------------
    df[COL_PENDIENTE] = (
        df["cantidad"] - df["entregado"]
    )

    # Nunca permitir negativos
    df[COL_PENDIENTE] = df[COL_PENDIENTE].clip(lower=0)

    # -----------------------------
    # Peso pendiente
    # -----------------------------
    df[COL_PESO_PENDIENTE] = (
        df[COL_PENDIENTE]
        * df["peso_unitario"]
    )

    # -----------------------------
    # Año y Mes (para futuros gráficos)
    # -----------------------------
    df["anio_entrega"] = df["fecha_entrega"].dt.year

    df["mes_entrega"] = (
        df["fecha_entrega"]
        .dt.strftime("%Y-%m")
    )

    return df