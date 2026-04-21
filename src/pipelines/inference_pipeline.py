"""
inference_pipeline.py

Runs the trained model on new data to generate predictions.
Input:  raw input file (CSV or similar)
Output: data/04-predictions/
"""

import os
import pandas as pd
from src.utils import get_logger

logger = get_logger(__name__)


class InferencePipeline:
    """
    Responsible for:
    - Loading the trained model
    - Preprocessing / feature-engineering new input data
    - Generating predictions
    - Saving predictions to disk
    """

    def __init__(self, config: dict):
        self.config = config
        self.output_dir = config["data"]["predictions_dir"]
        self.model_name = config["model"]["name"]
        self.model_version = config["model"]["version"]

    def run(self, input_path: str, output_path: str = None):
        logger.info(f"Loading model: {self.model_name} v{self.model_version}")
        model = self._load_model()

        logger.info(f"Loading input data from: {input_path}")
        # TODO: Load and preprocess input
        # df = pd.read_csv(input_path)
        # X = self._preprocess(df)

        # TODO: Generate predictions
        # predictions = model.predict(X)

        # TODO: Save predictions
        # output_path = output_path or os.path.join(self.output_dir, "predictions.csv")
        # pd.DataFrame({"prediction": predictions}).to_csv(output_path, index=False)
        # logger.info(f"Predictions saved to: {output_path}")

    def _load_model(self):
        import joblib
        path = f"models/{self.model_name}_v{self.model_version}.pkl"
        if not os.path.exists(path):
            raise FileNotFoundError(f"Model not found at {path}. Run training first.")
        return joblib.load(path)

    def _preprocess(self, df: pd.DataFrame) -> pd.DataFrame:
        """Apply the same preprocessing used during training."""
        # TODO: implement (ideally share logic with FeatureEngPipeline)
        return df
