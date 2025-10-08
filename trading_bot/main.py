import yaml
import os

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
        print(f"Market Symbols: {config.get('market', {}).get('symbols', [])}")
        print(f"Risk per trade: {config.get('risk', {}).get('risk_per_trade')}")
    else:
        print("Failed to load configuration. Exiting.")

if __name__ == "__main__":
    main()