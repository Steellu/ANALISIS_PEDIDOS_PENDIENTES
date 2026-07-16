# app.py

import streamlit as st

from config import (
    APP_TITLE,
    APP_ICON,
    LAYOUT,
)

from src.data.loader import load_excel
from src.data.validator import validate_columns
from src.data.transform import transform_data

from src.dashboard.sidebar import render_sidebar
from src.dashboard.filters import apply_filters

from src.pages.resumen import render


st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout=LAYOUT,
)

st.title(APP_TITLE)

uploaded_file = st.file_uploader(
    "Seleccione el archivo de pedidos pendientes",
    type=["xlsx", "xls"],
)

if uploaded_file is not None:

    try:

        df = load_excel(uploaded_file)

        validate_columns(df)

        df = transform_data(df)

        filtros = render_sidebar(df)

        df_filtrado = apply_filters(
            df,
            filtros,
        )

        render(df_filtrado)

    except Exception as e:

        st.error(e)

else:

    st.info("Seleccione un archivo Excel para comenzar.")