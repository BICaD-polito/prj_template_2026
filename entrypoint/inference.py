"""
inference.py — Application entrypoint for running model inference.

Usage:
    python entrypoint/inference.py --config config/local.yaml --input data/01-raw/input.csv
"""

import argparse
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import yaml
from src.pipelines.inference_pipeline import InferencePipeline
from src.utils import get_logger

logger = get_logger(__name__)


def parse_args():
    parser = argparse.ArgumentParser(description="Run model inference")
    parser.add_argument(
        "--config",
        type=str,
        default="config/local.yaml",
        help="Path to the YAML config file",
    )
    parser.add_argument(
        "--input",
        type=str,
        required=True,
        help="Path to the input data file",
    )
    parser.add_argument(
        "--output",
        type=str,
        default=None,
        help="Path to save predictions (default: data/04-predictions/)",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    logger.info(f"Loading config from: {args.config}")
    with open(args.config, "r") as f:
        config = yaml.safe_load(f)

    logger.info(f"Running inference on: {args.input}")
    pipeline = InferencePipeline(config)
    pipeline.run(input_path=args.input, output_path=args.output)
    logger.info("Inference complete.")


if __name__ == "__main__":
    main()
