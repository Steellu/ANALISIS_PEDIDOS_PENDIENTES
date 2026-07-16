from io import BytesIO

import pandas as pd


def exportar_analisis(
    kpis: dict,
    materiales: pd.DataFrame,
    clientes: pd.DataFrame,
    detalle: pd.DataFrame,
):
    """
    Genera el archivo Excel del análisis.
    Los DataFrames ya deben venir preparados para mostrarse.
    """

    output = BytesIO()

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        # ======================================
        # Hoja Resumen
        # ======================================

        resumen = pd.DataFrame({
            "Indicador": [
                "Peso pendiente (kg)",
                "Peso pendiente (t)",
                "Piezas pendientes",
                "Clientes",
                "Órdenes",
                "Productos",
            ],
            "Valor": [
                kpis["peso_total"],
                round(kpis["peso_total"] / 1000, 2),
                kpis["cantidad_pendiente"],
                kpis["clientes"],
                kpis["ordenes"],
                kpis["productos"],
            ],
        })

        resumen.to_excel(
            writer,
            sheet_name="Resumen",
            index=False,
        )

        # ======================================
        # Materiales
        # ======================================

        materiales.to_excel(
            writer,
            sheet_name="Materiales",
            index=False,
        )

        # ======================================
        # Clientes
        # ======================================

        clientes.to_excel(
            writer,
            sheet_name="Clientes",
            index=False,
        )

        # ======================================
        # Detalle
        # ======================================

        detalle.to_excel(
            writer,
            sheet_name="Detalle",
            index=False,
        )

    output.seek(0)

    return output