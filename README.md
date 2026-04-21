# 🤖 ML Project Template

A clean, opinionated starter template for machine learning projects.  
Clone it, fill in the `TODO` stubs, and ship.

---

## 📁 Project Structure

```
ml-project-template/
│
├── config/                        # Environment-specific configuration
│   ├── local.yaml                 # Local development settings
│   └── prod.yaml                  # Production settings
│
├── data/                          # Data at each stage of the pipeline
│   ├── 01-raw/                    # Original, unmodified source data
│   ├── 02-preprocessed/           # Cleaned and standardised data
│   ├── 03-features/               # Feature-engineered datasets
│   └── 04-predictions/            # Model output / inference results
│
├── entrypoint/                    # CLI entry points (run these directly)
│   ├── train.py                   # Kick off the training pipeline
│   └── inference.py               # Run the model on new data
│
├── notebooks/                     # Jupyter notebooks for exploration
│   ├── EDA.ipynb                  # Exploratory Data Analysis
│   └── Baseline.ipynb             # Baseline model benchmarking
│
├── src/                           # Core application source code
│   ├── pipelines/
│   │   ├── __init__.py
│   │   ├── feature_eng_pipeline.py   # raw → features transformation
│   │   ├── training_pipeline.py      # features → trained model
│   │   └── inference_pipeline.py     # new data → predictions
│   └── utils.py                   # Shared helpers (logger, config loader…)
│
├── tests/                         # Automated tests
│   ├── __init__.py
│   └── test_training.py           # Unit tests for the training pipeline
│
├── .gitlab-ci.yml                 # GitLab CI/CD pipeline definition
├── docker-compose.yml             # Multi-service Docker orchestration
├── Dockerfile                     # Container image definition
├── env.yaml                       # Conda environment (production)
├── env-dev.yaml                   # Conda environment (development)
├── Makefile                       # Shortcut commands
├── requirements-prod.txt          # Production Python dependencies
└── requirements-dev.txt           # Development Python dependencies
```

---

## 🚀 Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/<your-org>/ml-project-template.git
cd ml-project-template
```

### 2. Set up your environment

**Option A — pip (recommended for most students)**

```bash
# Create a virtual environment
python -m venv .venv
source .venv/bin/activate        # macOS / Linux
.venv\Scripts\activate           # Windows

# Install dev dependencies
pip install -r requirements-dev.txt
```

**Option B — Conda**

```bash
conda env create -f env-dev.yaml
conda activate ml-project-dev
```

### 3. Run the tests to verify the setup

```bash
make test
# or: pytest tests/ -v
```

### 4. Start exploring

Open `notebooks/EDA.ipynb` to begin analysing your data.

---

## ⚙️ Configuration

All behaviour is controlled by YAML config files in `config/`.

| File | Purpose |
|------|---------|
| `config/local.yaml` | Use during local development (debug logging, small batches) |
| `config/prod.yaml`  | Use in CI/CD and production (INFO logging, full dataset) |

Pass the config path to any entrypoint via `--config`:

```bash
python entrypoint/train.py --config config/local.yaml
```

---

## 🔄 Data Pipeline

Data flows through four numbered stages, each stored in its own directory:

```
data/01-raw/          ← put your source files here (CSV, JSON, etc.)
      ↓  FeatureEngPipeline (preprocessing + feature creation)
data/03-features/     ← model-ready feature matrices
      ↓  TrainingPipeline
models/               ← saved model artefacts (.pkl)
      ↓  InferencePipeline
data/04-predictions/  ← output predictions
```

> **Note:** `data/02-preprocessed/` is reserved for an optional intermediate cleaning step before feature engineering.

---

## 🏋️ Training

```bash
# Using Make
make train CONFIG=config/local.yaml

# Or directly
python entrypoint/train.py --config config/local.yaml
```

The training pipeline will:
1. Load features from `data/03-features/`
2. Split data into train / validation / test sets
3. Train and evaluate the model
4. Save the model to `models/`

---

## 🔮 Inference

```bash
# Using Make
make inference CONFIG=config/local.yaml INPUT=data/01-raw/new_data.csv

# Or directly
python entrypoint/inference.py \
    --config config/local.yaml \
    --input  data/01-raw/new_data.csv \
    --output data/04-predictions/results.csv
```

---

## 🧪 Testing

```bash
# Run all tests
make test

# Run with coverage report
make test-cov

# Run a specific test file
pytest tests/test_training.py -v
```

Tests live in `tests/`. Add a new file `tests/test_<module>.py` for each pipeline or utility module you create.

---

## 📓 Notebooks

| Notebook | Purpose |
|----------|---------|
| `notebooks/EDA.ipynb` | Explore raw data: distributions, missing values, correlations |
| `notebooks/Baseline.ipynb` | Establish a simple baseline to benchmark your model against |

> **Best practice:** Notebooks are for exploration only. Once you have working code, move it into `src/pipelines/` so it can be tested and reused.

---

## 🐳 Docker

```bash
# Build the image
make docker-build

# Run training in a container
docker-compose run train

# Run inference in a container
docker-compose run inference
```

Volumes are mounted so `data/` and `models/` persist outside the container.

---

## 🔧 Make Commands

Run `make help` to see all available commands:

| Command | Description |
|---------|-------------|
| `make install` | Install production dependencies |
| `make install-dev` | Install development dependencies |
| `make lint` | Run black, isort, flake8 |
| `make test` | Run the test suite |
| `make test-cov` | Run tests with coverage |
| `make train` | Run the training pipeline |
| `make inference` | Run inference (set `INPUT=`) |
| `make docker-build` | Build the Docker image |
| `make docker-train` | Run training inside Docker |
| `make clean` | Remove `__pycache__` and `.pyc` files |

---

## 🏗️ How to Implement Your Project

Follow these steps to go from template to working model:

### Step 1 — Add your raw data
Drop your source files into `data/01-raw/`.

### Step 2 — Implement feature engineering
Open `src/pipelines/feature_eng_pipeline.py` and fill in:
- `_create_features()` — add derived columns
- `_encode_categoricals()` — encode string columns
- `_scale_features()` — normalise numeric columns

### Step 3 — Implement training
Open `src/pipelines/training_pipeline.py` and fill in:
- `_train()` — instantiate and fit your model
- `_evaluate()` — compute and return metrics

### Step 4 — Implement inference
Open `src/pipelines/inference_pipeline.py` and fill in:
- `_preprocess()` — apply the same transforms used in training
- `run()` — load, predict, and save results

### Step 5 — Write tests
Add tests to `tests/test_training.py` (or create new test files) for each component you implement.

### Step 6 — Update config
Edit `config/local.yaml` and `config/prod.yaml` with your model's hyperparameters.

---

## 📦 Dependencies

Add your model-specific libraries to the requirements files:

```
# requirements-prod.txt
xgboost>=2.0.0
lightgbm>=4.0.0
# or: torch, tensorflow, etc.
```

---

## 🤝 Contributing

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Make your changes and add tests
3. Run `make lint && make test` — all checks must pass
4. Open a Merge Request

---

## 📄 License

This template is provided for educational use. Replace this section with your project's licence.
