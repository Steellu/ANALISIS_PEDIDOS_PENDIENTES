# src/services/analytics.py

from src.utils.constants import (
    COL_PENDIENTE,
    COL_PESO_PENDIENTE,
)


def get_kpis(df):
    """
    Devuelve los indicadores principales.
    """

    return {
        "peso_total": df[COL_PESO_PENDIENTE].sum(),
        "cantidad_pendiente": df[COL_PENDIENTE].sum(),
        "clientes": df["cliente"].nunique(),
        "ordenes": df["ov"].nunique(),
        "productos": len(df),
    }


def peso_por_material(df):
    """
    Peso pendiente agrupado por material.
    """

    return (
        df.groupby("material", as_index=False)[COL_PESO_PENDIENTE]
        .sum()
        .sort_values(COL_PESO_PENDIENTE, ascending=False)
    )


def peso_por_cliente(df):
    """
    Peso pendiente agrupado por cliente.
    """

    return (
        df.groupby("cliente", as_index=False)[COL_PESO_PENDIENTE]
        .sum()
        .sort_values(COL_PESO_PENDIENTE, ascending=False)
    )


def peso_por_ov(df):
    """
    Peso pendiente agrupado por OV.
    """

    return (
        df.groupby(
            ["ov", "cliente"],
            as_index=False
        )[COL_PESO_PENDIENTE]
        .sum()
        .sort_values(COL_PESO_PENDIENTE, ascending=False)
    )


def peso_por_fecha(df):
    """
    Peso pendiente por fecha de entrega.
    """

    return (
        df.groupby(
            "fecha_entrega",
            as_index=False
        )[COL_PESO_PENDIENTE]
        .sum()
        .sort_values("fecha_entrega")
    )
    
def agregar_toneladas(df):
    """
    Agrega una columna en toneladas sin modificar la de kg.
    """

    resultado = df.copy()

    resultado["peso_pendiente_t"] = (
        resultado[COL_PESO_PENDIENTE] / 1000
    )

    return resultado