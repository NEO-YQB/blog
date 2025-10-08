import pytest
import pandas as pd
from trading_bot.data.data_loader import standardize_data, load_mock_data

@pytest.fixture
def mock_ohlcv_df():
    """Fixture for a valid OHLCV DataFrame."""
    data = {
        'Timestamp': ['2023-01-01T00:00:00Z', '2023-01-01T01:00:00Z'],
        'Open': [100, 102],
        'High': [103, 104],
        'Low': [99, 101],
        'Close': [102, 103],
        'Volume': [1000, 1200]
    }
    return pd.DataFrame(data)

@pytest.fixture
def mock_malformed_df():
    """Fixture for a malformed OHLCV DataFrame."""
    data = {
        'Time': ['2023-01-01T00:00:00Z'], # Incorrect column name
        'Open': ['100'], # String instead of number
        'High': [103],
        'Low': [99],
        'Close': [None], # Missing value
        'Volume': [1000]
    }
    return pd.DataFrame(data)

def test_standardize_data_success(mock_ohlcv_df):
    """Test successful standardization of a valid DataFrame."""
    df = standardize_data(mock_ohlcv_df)

    assert 'timestamp' in df.columns
    assert pd.api.types.is_datetime64_ns_dtype(df['timestamp'])

    for col in ['open', 'high', 'low', 'close', 'volume']:
        assert pd.api.types.is_numeric_dtype(df[col])

    assert not df.isnull().values.any()

def test_standardize_data_missing_columns():
    """Test that standardize_data raises an error for missing required columns."""
    df = pd.DataFrame({'Timestamp': ['2023-01-01'], 'Open': [100]})
    with pytest.raises(ValueError):
        standardize_data(df)

def test_standardize_data_fills_na(mock_ohlcv_df):
    """Test that standardize_data correctly forward-fills missing values."""
    mock_ohlcv_df.loc[1, 'Close'] = None
    df = standardize_data(mock_ohlcv_df)
    assert df.loc[1, 'close'] == df.loc[0, 'close']

def test_load_mock_data_success(tmp_path):
    """Test loading a valid mock CSV file."""
    csv_file = tmp_path / "data.csv"
    csv_file.write_text("Timestamp,Open,High,Low,Close,Volume\n"
                        "2023-01-01T00:00:00Z,100,103,99,102,1000")

    df = load_mock_data(str(csv_file))

    assert df is not None
    assert df.shape[0] == 1
    assert 'timestamp' in df.columns

def test_load_mock_data_file_not_found():
    """Test that load_mock_data returns None for a non-existent file."""
    df = load_mock_data("non_existent_file.csv")
    assert df is None