"""TRACER - Intent classifier that learns from LLM responses."""
import json
from typing import Any
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import cross_val_score
import joblib
import base64
import io


# Core intents for appointment booking
DEFAULT_INTENTS = [
    "booking_request",      # "I need service Tuesday"
    "availability_check",  # "Do you have Friday open?"
    "pricing_inquiry",    # "How much do you charge?"
    "general_question",   # "What services do you offer?"
    "complaint",          # "Your guy was late"
    "urgent_emergency",   # "My AC is flooding!"
    "scheduling_help",    # "How does this work?"
    "confirmation",     # "Is it confirmed?"
    "cancellation",     # "I need to cancel"
    "other",           # Fallback
]


class TracerClassifier:
    """ML intent classifier with auto-training from LLM."""

    def __init__(
        self,
        intents: list[str] | None = None,
        confidence_threshold: float = 0.95,
    ):
        self.intents = intents or DEFAULT_INTENTS
        self.confidence_threshold = confidence_threshold
        self.pipeline = self._create_pipeline()
        self.is_trained = False
        self.training_examples: dict[str, list[str]] = {intent: [] for intent in self.intents}

    def _create_pipeline(self) -> Pipeline:
        """Create sklearn pipeline."""
        return Pipeline([
            ("tfidf", TfidfVectorizer(
                ngram_range=(1, 2),
                max_features=1000,
                min_df=1,
            )),
            ("clf", LogisticRegression(
                max_iter=1000,
                class_weight="balanced",
                random_state=42,
            )),
        ])

    def add_example(self, text: str, intent: str) -> None:
        """Add training example."""
        if intent not in self.intents:
            self.intents.append(intent)
            self.training_examples[intent] = []

        self.training_examples[intent].append(text)
        self.is_trained = False  # Need retrain

    def train(self) -> dict[str, float]:
        """Train the model."""
        if not self.training_examples:
            return {"accuracy": 0.0, "message": "No training examples"}

        X = []
        y = []

        for intent, examples in self.training_examples.items():
            for text in examples:
                X.append(text)
                y.append(intent)

        if len(set(y)) < 2:
            return {"accuracy": 0.0, "message": "Need at least 2 intents"}

        try:
            self.pipeline.fit(X, y)
            self.is_trained = True

            # Cross-validation score
            if len(X) >= 10:
                scores = cross_val_score(self.pipeline, X, y, cv=min(5, len(X)))
                accuracy = float(np.mean(scores))
            else:
                accuracy = 1.0 if len(X) > 0 else 0.0

            return {
                "accuracy": accuracy,
                "examples": len(X),
                "intents": len(self.intents),
            }
        except Exception as e:
            return {"accuracy": 0.0, "error": str(e)}

    def predict(self, text: str) -> dict[str, Any]:
        """Predict intent with confidence."""
        if not self.is_trained:
            # Try to train first
            result = self.train()
            if not self.is_trained:
                return {
                    "intent": "other",
                    "confidence": 0.0,
                    "needs_llm": True,
                    "error": "Not trained",
                }

        try:
            prediction = self.pipeline.predict([text])[0]
            probabilities = self.pipeline.predict_proba([text])[0]
            confidence = float(max(probabilities))

            # Check if confident enough
            if confidence >= self.confidence_threshold:
                return {
                    "intent": prediction,
                    "confidence": confidence,
                    "needs_llm": False,
                }
            else:
                return {
                    "intent": prediction,
                    "confidence": confidence,
                    "needs_llm": True,  # Route to LLM for ambiguous cases
                }
        except Exception as e:
            return {
                "intent": "other",
                "confidence": 0.0,
                "needs_llm": True,
                "error": str(e),
            }

    def export_model(self) -> bytes:
        """Export trained model as bytes."""
        if not self.is_trained:
            raise ValueError("Model not trained")

        buffer = io.BytesIO()
        joblib.dump(self.pipeline, buffer)
        return buffer.getvalue()

    def import_model(self, model_bytes: bytes) -> None:
        """Import model from bytes."""
        buffer = io.BytesIO(model_bytes)
        self.pipeline = joblib.load(buffer)
        self.is_trained = True

    def get_examples_count(self) -> dict[str, int]:
        """Get count of examples per intent."""
        return {
            intent: len(examples)
            for intent, examples in self.training_examples.items()
        }


class TracerManager:
    """Manager for multiple organization TRACER models."""

    def __init__(self):
        self._models: dict[str, TracerClassifier] = {}

    def get_model(
        self,
        organization_id: str,
        intents: list[str] | None = None,
        confidence_threshold: float = 0.95,
    ) -> TracerClassifier:
        """Get or create model for organization."""
        if organization_id not in self._models:
            self._models[organization_id] = TracerClassifier(
                intents=intents,
                confidence_threshold=confidence_threshold,
            )
        return self._models[organization_id]

    def delete_model(self, organization_id: str) -> None:
        """Delete model for organization."""
        if organization_id in self._models:
            del self._models[organization_id]

    def has_model(self, organization_id: str) -> bool:
        """Check if model exists."""
        return organization_id in self._models and self._models[organization_id].is_trained


# Global manager
tracer_manager = TracerManager()


def get_tracer(organization_id: str, settings: dict | None = None) -> TracerClassifier:
    """Get TRACER instance for organization."""
    from appointmentbooker.config import get_settings

    cfg = get_settings()
    return tracer_manager.get_model(
        organization_id,
        confidence_threshold=cfg.tracer_confidence_threshold,
    )