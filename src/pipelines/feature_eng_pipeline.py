"""
feature_eng_pipeline.py

Transforms preprocessed data into model-ready features.
Input:  data/02-preprocessed/
Output: data/03-features/
"""

import os
import pandas as pd
from src.utils import get_logger

logger = get_logger(__name__)


class FeatureEngPipeline:
    """
    Responsible for feature engineering:
    - Loading cleaned/preprocessed data
    - Creating new features
    - Encoding categorical variables
    - Scaling / normalizing
    - Saving feature-engineered datasets
    """

    def __init__(self, config: dict):
        self.config = config
        self.input_dir = config["data"]["preprocessed_dir"]
        self.output_dir = config["data"]["features_dir"]

    def run(self):
        logger.info("Starting feature engineering pipeline...")
        os.makedirs(self.output_dir, exist_ok=True)

        # TODO: Load your preprocessed data
        # df = pd.read_csv(os.path.join(self.input_dir, "data.csv"))

        # TODO: Add feature engineering steps
        # df = self._create_features(df)
        # df = self._encode_categoricals(df)
        # df = self._scale_features(df)

        # TODO: Save feature-engineered data
        # df.to_csv(os.path.join(self.output_dir, "features.csv"), index=False)

        logger.info(f"Features saved to: {self.output_dir}")

    def _create_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add derived features."""
        # TODO: implement
        return df

    def _encode_categoricals(self, df: pd.DataFrame) -> pd.DataFrame:
        """One-hot encode or label-encode categorical columns."""
        # TODO: implement
        return df

    def _scale_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Normalize or standardize numeric features."""
        # TODO: implement
        return df
