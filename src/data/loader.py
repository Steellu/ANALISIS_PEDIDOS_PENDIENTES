# src/data/loader.py

import pandas as pd
import streamlit as st


@st.cache_data(show_spinner=False)
def load_excel(uploaded_file):
    """
    Lee un archivo Excel (.xlsx o .xls) y devuelve un DataFrame.

    Parameters
    ----------
    uploaded_file : UploadedFile

    Returns
    -------
    pandas.DataFrame
    """

    if uploaded_file is None:
        return None

    try:
        df = pd.read_excel(uploaded_file)
        return df

    except Exception as e:
        raise Exception(f"No fue posible leer el archivo.\n{e}")