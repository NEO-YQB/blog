import yaml
import os
from .data.data_loader import load_mock_data

def load_config(config_path='config/config.yml'):
    """Loads the YAML configuration file."""
    if not os.path.exists(config_path):
        print(f"Error: Configuration file not found at '{config_path}'")
        return None

    with open(config_path, 'r') as f:
        try:
            config = yaml.safe_load(f)
            return config
        except yaml.YAMLError as e:
            print(f"Error parsing YAML file: {e}")
            return None

def main():
    """Main function to run the bot skeleton."""
    print("--- Trading Bot Skeleton ---")
    config = load_config()

    if config:
        print("Configuration loaded successfully!")
    else:
        print("Failed to load configuration. Exiting.")
        return

    print("\n--- Loading Data ---")
    # In a real scenario, the file path would be determined by the config
    mock_data_path = "data/mock_btc_usdt_1h.csv"
    market_data = load_mock_data(mock_data_path)

    if market_data is not None:
        print("Market data loaded and standardized successfully!")
        print("Data Head:")
        print(market_data.head())
        print("\nData Info:")
        market_data.info()
    else:
        print("Failed to load market data.")

if __name__ == "__main__":
    main()