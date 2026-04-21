"""
training_pipeline.py

Trains the ML model using engineered features.
Input:  data/03-features/
Output: saved model artifact
"""

import os
import pandas as pd
from src.utils import get_logger

logger = get_logger(__name__)


class TrainingPipeline:
    """
    Responsible for:
    - Loading feature data
    - Splitting into train / validation / test sets
    - Training the model
    - Evaluating performance
    - Saving the trained model
    """

    def __init__(self, config: dict):
        self.config = config
        self.input_dir = config["data"]["features_dir"]
        self.model_params = config["model"]["params"]
        self.train_config = config["training"]

    def run(self):
        logger.info("Starting training pipeline...")

        # TODO: Load features
        # df = pd.read_csv(os.path.join(self.input_dir, "features.csv"))
        # X, y = df.drop("target", axis=1), df["target"]

        # TODO: Split data
        # X_train, X_test, y_train, y_test = self._split(X, y)

        # TODO: Train model
        # model = self._train(X_train, y_train)

        # TODO: Evaluate
        # metrics = self._evaluate(model, X_test, y_test)
        # logger.info(f"Evaluation metrics: {metrics}")

        # TODO: Save model
        # self._save_model(model)

        logger.info("Training pipeline complete.")

    def _split(self, X, y):
        from sklearn.model_selection import train_test_split
        test_size = self.train_config.get("test_size", 0.2)
        random_state = self.model_params.get("random_state", 42)
        return train_test_split(X, y, test_size=test_size, random_state=random_state)

    def _train(self, X_train, y_train):
        """Instantiate and fit the model."""
        # TODO: Replace with your model
        raise NotImplementedError("Implement _train() with your model of choice.")

    def _evaluate(self, model, X_test, y_test) -> dict:
        """Return a dict of evaluation metrics."""
        # TODO: implement metrics (accuracy, F1, RMSE, etc.)
        raise NotImplementedError("Implement _evaluate().")

    def _save_model(self, model):
        """Persist the trained model to disk."""
        import joblib
        os.makedirs("models", exist_ok=True)
        model_name = self.config["model"]["name"]
        model_version = self.config["model"]["version"]
        path = f"models/{model_name}_v{model_version}.pkl"
        joblib.dump(model, path)
        logger.info(f"Model saved to: {path}")
