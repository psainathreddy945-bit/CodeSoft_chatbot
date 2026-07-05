from pathlib import Path
import os

try:
    from sklearn.pipeline import Pipeline
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    import joblib
    SKLEARN_AVAILABLE = True
except Exception as e:
    SKLEARN_AVAILABLE = False
    _IMPORT_ERROR = e

# Prefer model inside package models/ but fall back to repository root models/
PACKAGE_MODELS_DIR = Path(__file__).parent / "models"
PACKAGE_MODEL_PATH = PACKAGE_MODELS_DIR / "text_model.joblib"
REPO_MODEL_PATH = Path(__file__).parent.parent / "models" / "text_model.joblib"


def ensure_model_dir():
    PACKAGE_MODELS_DIR.mkdir(parents=True, exist_ok=True)


def train_model(texts, labels, model_path=None):
    """Train and save a simple TF-IDF + LogisticRegression pipeline.

    Returns the saved model path.
    """
    if not SKLEARN_AVAILABLE:
        raise ImportError(f"Missing dependencies: {_IMPORT_ERROR}")
    if model_path:
        model_path = Path(model_path)
    else:
        model_path = PACKAGE_MODEL_PATH
    ensure_model_dir()
    pipe = Pipeline([
        ("tfidf", TfidfVectorizer()),
        ("clf", LogisticRegression(max_iter=1000)),
    ])
    pipe.fit(texts, labels)
    joblib.dump(pipe, model_path)
    return model_path


def load_model(model_path=None):
    if not SKLEARN_AVAILABLE:
        raise ImportError(f"Missing dependencies: {_IMPORT_ERROR}")
    # check explicit path, then package path, then repo fallback
    if model_path:
        p = Path(model_path)
        if p.exists():
            return joblib.load(p)
        raise FileNotFoundError(f"No model found at {p}")
    if PACKAGE_MODEL_PATH.exists():
        return joblib.load(PACKAGE_MODEL_PATH)
    if REPO_MODEL_PATH.exists():
        return joblib.load(REPO_MODEL_PATH)
    raise FileNotFoundError("No model found in package or repo models/ directory")


def predict(texts, model_path=None):
    """Predict labels for a single string or list of strings."""
    mdl = load_model(model_path)
    single = isinstance(texts, str)
    inputs = [texts] if single else texts
    preds = mdl.predict(inputs)
    return preds
