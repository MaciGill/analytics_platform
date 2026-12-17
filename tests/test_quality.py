import pandas as pd

from src.quality import validate_required_columns


def test_validate_required_columns_returns_empty_list_for_valid_dataframe():
    # Arrange
    df = pd.DataFrame({
        "LIMIT_BAL": [50000, 100000],
        "AGE": [25, 35],
        "DEFAULT": [0, 1]
    })

    required_columns = [
        "LIMIT_BAL",
        "AGE",
        "DEFAULT"
    ]

    # Act
    result = validate_required_columns(
        df,
        required_columns
    )

    # Assert
    assert result == []


def test_validate_required_columns_returns_missing_columns():
    # Arrange
    df = pd.DataFrame({
        "LIMIT_BAL": [50000, 100000],
        "DEFAULT": [0, 1]
    })

    required_columns = [
        "LIMIT_BAL",
        "AGE",
        "DEFAULT"
    ]

    # Act
    result = validate_required_columns(
        df,
        required_columns
    )

    # Assert
    assert result == ["AGE"]



def test_validate_required_columns_returns_multiple_missing_columns():
    df = pd.DataFrame({
        "LIMIT_BAL": [50000],
        "DEFAULT": [0]
    })

    required_columns = ["LIMIT_BAL", "AGE", "EDUCATION", "DEFAULT"]

    result = validate_required_columns(df, required_columns)

    assert result == ["AGE", "EDUCATION"]


def test_validate_required_columns_handles_empty_dataframe():
    df = pd.DataFrame()

    required_columns = ["LIMIT_BAL", "AGE"]

    result = validate_required_columns(df, required_columns)

    assert result == ["LIMIT_BAL", "AGE"]


def test_validate_required_columns_handles_empty_required_columns():
    df = pd.DataFrame({
        "LIMIT_BAL": [50000]
    })

    result = validate_required_columns(df, [])

    assert result == []    