import json
import os


def read_config(config_path='config.json'):
    """Read configuration file and validate values"""

    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Configuration file not found: {config_path}")

    with open(config_path, 'r', encoding='utf-8') as config_file:
        config = json.load(config_file)

    # Validate browser
    browser = config.get('browser', '').lower()
    if browser not in ['chrome', 'firefox', 'edge']:
        raise ValueError(f"Unsupported browser: {browser}. Supported: Chrome, Firefox, Edge.")

    # Validate implicit_wait
    implicit_wait = config.get('implicit_wait')
    if not isinstance(implicit_wait, int) or implicit_wait <= 0:
        raise ValueError(f"Invalid implicit_wait value: {implicit_wait}. Must be a positive integer.")

    return config

