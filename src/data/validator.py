# src/data/validator.py

from src.utils.constants import COLUMN_MAPPING


def validate_columns(df):
    """
    Verifica que el Excel contenga todas las columnas necesarias.

    Parameters
    ----------
    df : pandas.DataFrame

    Raises
    ------
    ValueError
        Si falta alguna columna.
    """

    expected_columns = list(COLUMN_MAPPING.keys())

    missing = [
        column
        for column in expected_columns
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            "El archivo no contiene las siguientes columnas:\n\n"
            + "\n".join(f"• {c}" for c in missing)
        )

    return True