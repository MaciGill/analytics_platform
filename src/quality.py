import pandas as pd


def validate_required_columns(
    df: pd.DataFrame,
    required_columns: list[str]
) -> list[str]:
    """
    Validate whether a DataFrame contains all required columns.

    Parameters
    ----------
    df : pd.DataFrame
        DataFrame to validate.

    required_columns : list[str]
        List of columns required for further analysis.

    Returns
    -------
    list[str]
        Missing column names. Returns an empty list if
        all required columns are present.
    """

    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    return missing_columns