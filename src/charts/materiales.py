# src/charts/materiales.py

import plotly.express as px

from src.utils.constants import COL_PESO_PENDIENTE


def chart_materiales(df):

    fig = px.bar(
        df,
        x=COL_PESO_PENDIENTE,
        y="material",
        orientation="h",
        text=COL_PESO_PENDIENTE,
        title="Peso pendiente por material",
    )

    fig.update_layout(
        yaxis=dict(categoryorder="total ascending"),
        xaxis_title="Peso pendiente (kg)",
        yaxis_title="Material",
        height=500,
    )

    fig.update_traces(texttemplate="%{text:,.0f}")

    return fig