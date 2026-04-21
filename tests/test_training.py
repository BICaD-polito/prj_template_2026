"""
test_training.py — Unit tests for the training pipeline.

Run with:
    pytest tests/
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.pipelines.training_pipeline import TrainingPipeline
from src.pipelines.feature_eng_pipeline import FeatureEngPipeline


# ── Fixtures ──────────────────────────────────────────────────────────────────

@pytest.fixture
def sample_config():
    return {
        "environment": "local",
        "data": {
            "raw_dir": "data/01-raw",
            "preprocessed_dir": "data/02-preprocessed",
            "features_dir": "data/03-features",
            "predictions_dir": "data/04-predictions",
        },
        "model": {
            "name": "test_model",
            "version": "0.0.1",
            "params": {
                "learning_rate": 0.01,
                "n_estimators": 10,
                "random_state": 0,
            },
        },
        "training": {
            "test_size": 0.2,
            "validation_size": 0.1,
            "batch_size": 16,
            "epochs": 1,
        },
    }


# ── Tests ──────────────────────────────────────────────────────────────────────

class TestTrainingPipeline:
    def test_instantiation(self, sample_config):
        """TrainingPipeline should instantiate without errors."""
        pipeline = TrainingPipeline(sample_config)
        assert pipeline is not None

    def test_config_loaded(self, sample_config):
        """Pipeline should correctly read hyperparams from config."""
        pipeline = TrainingPipeline(sample_config)
        assert pipeline.model_params["random_state"] == 0
        assert pipeline.train_config["test_size"] == 0.2

    # TODO: Add more tests as you implement the pipeline
    # def test_split_sizes(self, sample_config): ...
    # def test_model_saved(self, sample_config, tmp_path): ...


class TestFeatureEngPipeline:
    def test_instantiation(self, sample_config):
        """FeatureEngPipeline should instantiate without errors."""
        pipeline = FeatureEngPipeline(sample_config)
        assert pipeline is not None

    # TODO: Add tests for feature transformations
    # def test_create_features_output_shape(self): ...
    # def test_encode_categoricals_no_object_columns(self): ...
