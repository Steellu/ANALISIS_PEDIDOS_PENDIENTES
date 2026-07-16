# src/pages/resumen.py

import streamlit as st

from src.pages import clientes
from src.services.analytics import (
    agregar_toneladas,
    get_kpis,
    peso_por_material,
    peso_por_cliente,
)

from src.dashboard.cards import mostrar_cards

from src.charts.materiales import chart_materiales
from src.charts.clientes import chart_clientes
from src.reports.excel import exportar_analisis


def render(df):

    st.title("🏭 Análisis de Pedidos Pendientes")

    # ===============================
    # KPIs
    # ===============================

    kpis = get_kpis(df)

    mostrar_cards(kpis)

    st.divider()

    # ===============================
    # Materiales
    # ===============================

    materiales = peso_por_material(df)

    st.plotly_chart(
        chart_materiales(materiales),
        use_container_width=True,
    )

    tabla_materiales = agregar_toneladas(materiales)

    tabla_materiales = tabla_materiales.rename(
        columns={
            "material": "Material",
            "peso_pendiente": "Peso Pendiente (kg)",
            "peso_pendiente_t": "Peso Pendiente (t)",
        }
    )

    st.subheader("Detalle por material")

    st.dataframe(
        tabla_materiales,
        use_container_width=True,
        hide_index=True,
    )

    st.divider()

    # ===============================
    # Clientes
    # ===============================

    clientes = peso_por_cliente(df)

    st.plotly_chart(
        chart_clientes(clientes),
        use_container_width=True,
    )

    tabla_clientes = agregar_toneladas(clientes)

    tabla_clientes = tabla_clientes.rename(
        columns={
            "cliente": "Cliente",
            "peso_pendiente": "Peso Pendiente (kg)",
            "peso_pendiente_t": "Peso Pendiente (t)",
        }
    )

    st.subheader("Detalle por cliente")

    st.dataframe(
        tabla_clientes,
        use_container_width=True,
        hide_index=True,
    )

    st.divider()

    # ===============================
    # Detalle
    # ===============================

    detalle = df[
        [
            "fecha_entrega",
            "ov",
            "cliente",
            "material",
            "codigo",
            "producto",
            "cantidad",
            "entregado",
            "pendiente",
            "peso_unitario",
            "peso_pendiente",
        ]
    ].copy()

    detalle["peso_pendiente_t"] = (
        detalle["peso_pendiente"] / 1000
    )

    detalle = detalle.rename(
        columns={
            "fecha_entrega": "Fecha Entrega",
            "ov": "OV",
            "cliente": "Cliente",
            "material": "Material",
            "codigo": "Código",
            "producto": "Producto",
            "cantidad": "Cantidad",
            "entregado": "Entregado",
            "pendiente": "Pendiente",
            "peso_unitario": "Peso Unitario (kg)",
            "peso_pendiente": "Peso Pendiente (kg)",
            "peso_pendiente_t": "Peso Pendiente (t)",
        }
    )

    st.subheader("Detalle")

    st.dataframe(
        detalle,
        use_container_width=True,
        hide_index=True,
    )

    # ===============================
    # Exportar
    # ===============================

    excel = exportar_analisis(
        kpis=kpis,
        materiales=tabla_materiales,
        clientes=tabla_clientes,
        detalle=detalle,
    )

    st.download_button(
        "📥 Descargar análisis en Excel",
        data=excel,
        file_name="Analisis_Pedidos_Pendientes.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True,
    )