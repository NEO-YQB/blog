import pandas as pd
import os

def standardize_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardizes the OHLCV data.
    - Renames columns to lowercase.
    - Converts 'timestamp' to datetime objects.
    - Ensures OHLCV columns are numeric.
    - Handles missing values.
    """
    # Rename columns to lowercase
    df.columns = [col.lower() for col in df.columns]

    # Standardize column names
    required_columns = {'timestamp', 'open', 'high', 'low', 'close', 'volume'}
    if not required_columns.issubset(df.columns):
        raise ValueError(f"Dataframe must contain the following columns: {required_columns}")

    # Convert timestamp to datetime
    df['timestamp'] = pd.to_datetime(df['timestamp'])

    # Ensure OHLCV columns are numeric
    for col in ['open', 'high', 'low', 'close', 'volume']:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    # Handle missing values (e.g., forward fill)
    df.ffill(inplace=True)

    return df

def load_mock_data(file_path: str):
    """
    Loads and standardizes OHLCV data from a mock CSV file.

    Args:
        file_path (str): The path to the CSV file.

    Returns:
        pd.DataFrame: A standardized DataFrame or None if an error occurs.
    """
    if not os.path.exists(file_path):
        print(f"Error: Data file not found at '{file_path}'")
        return None

    try:
        df = pd.read_csv(file_path)
        standardized_df = standardize_data(df)
        return standardized_df
    except Exception as e:
        print(f"Error processing data from '{file_path}': {e}")
        return None