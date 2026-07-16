# src/charts/clientes.py

import plotly.express as px

from src.utils.constants import COL_PESO_PENDIENTE


def chart_clientes(df):

    fig = px.bar(
        df,
        x=COL_PESO_PENDIENTE,
        y="cliente",
        orientation="h",
        text=COL_PESO_PENDIENTE,
        title="Peso pendiente por cliente",
    )

    fig.update_layout(
        yaxis=dict(categoryorder="total ascending"),
        xaxis_title="Peso pendiente (kg)",
        yaxis_title="Cliente",
        height=700,
    )

    fig.update_traces(texttemplate="%{text:,.0f}")

    return fig