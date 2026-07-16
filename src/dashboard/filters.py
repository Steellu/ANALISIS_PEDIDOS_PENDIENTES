# src/dashboard/filters.py


def apply_filters(df, filtros):
    """
    Aplica los filtros seleccionados.
    """

    resultado = df.copy()

    if filtros["cliente"] != "Todos":
        resultado = resultado[
            resultado["cliente"] == filtros["cliente"]
        ]

    if filtros["material"] != "Todos":
        resultado = resultado[
            resultado["material"] == filtros["material"]
        ]

    return resultado