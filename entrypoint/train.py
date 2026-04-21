"""
train.py — Application entrypoint for model training.

Usage:
    python entrypoint/train.py --config config/local.yaml
"""

import argparse
import sys
import os

# Ensure the project root is on the path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import yaml
from src.pipelines.training_pipeline import TrainingPipeline
from src.utils import get_logger

logger = get_logger(__name__)


def parse_args():
    parser = argparse.ArgumentParser(description="Train the ML model")
    parser.add_argument(
        "--config",
        type=str,
        default="config/local.yaml",
        help="Path to the YAML config file",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    logger.info(f"Loading config from: {args.config}")
    with open(args.config, "r") as f:
        config = yaml.safe_load(f)

    logger.info("Starting training pipeline...")
    pipeline = TrainingPipeline(config)
    pipeline.run()
    logger.info("Training complete.")


if __name__ == "__main__":
    main()
