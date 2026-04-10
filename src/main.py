#!/usr/bin/env python3
"""
Main entry point for the data science project.
"""

import logging
import yaml
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def load_config():
    """Load configuration from config/config.yaml"""
    config_path = Path(__file__).parent.parent / 'config' / 'config.yaml'
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)

def main():
    """Main function"""
    logger.info("Starting data science project")
    config = load_config()
    logger.info(f"Loaded config: {config}")
    # Add your main logic here
    logger.info("Data science project completed")

if __name__ == "__main__":
    main()