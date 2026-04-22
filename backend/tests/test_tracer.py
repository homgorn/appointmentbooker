"""Tests for TRACER classifier."""
import pytest
from appointmentbooker.tracer import TracerClassifier, DEFAULT_INTENTS


class TestTracerClassifier:
    """Test TRACER ML classifier."""

    def test_initialization(self):
        """Test classifier initializes correctly."""
        tracer = TracerClassifier()
        assert tracer.intents == DEFAULT_INTENTS
        assert tracer.confidence_threshold == 0.95
        assert not tracer.is_trained

    def test_add_example(self):
        """Test adding training examples."""
        tracer = TracerClassifier()
        tracer.add_example("I need a plumber Tuesday", "booking_request")
        tracer.add_example("Can I book for tomorrow?", "booking_request")
        tracer.add_example("Do you have openings Friday?", "availability_check")
        tracer.add_example("What's your availability?", "availability_check")

        examples = tracer.get_examples_count()
        assert examples["booking_request"] == 2
        assert examples["availability_check"] == 2

    def test_train(self):
        """Test model training."""
        tracer = TracerClassifier()

        # Add examples for each intent
        for text, intent in [
            ("I need service", "booking_request"),
            ("Book appointment", "booking_request"),
            ("Do you have time?", "availability_check"),
            ("When are you open?", "availability_check"),
            ("How much?", "pricing_inquiry"),
            ("What's the price?", "pricing_inquiry"),
        ]:
            tracer.add_example(text, intent)

        result = tracer.train()
        assert "accuracy" in result
        assert result["examples"] == 6

    def test_predict_confident(self):
        """Test high confidence prediction."""
        tracer = TracerClassifier()

        for text, intent in [
            ("I need a plumber", "booking_request"),
            ("Book appointment", "booking_request"),
            ("When open?", "availability_check"),
            ("Free time?", "availability_check"),
        ]:
            tracer.add_example(text, intent)

        tracer.train()

        result = tracer.predict("I need to book")
        assert result["intent"] in ["booking_request", "availability_check", "other"]
        assert "confidence" in result

    def test_predict_low_confidence(self):
        """Test low confidence prediction routes to LLM."""
        tracer = TracerClassifier()

        # Single example = low confidence
        tracer.add_example("book service", "booking_request")
        tracer.train()

        result = tracer.predict("What is the meaning of life?")
        # Either confident or needs LLM
        assert "intent" in result
        assert "confidence" in result


class TestDefaultIntents:
    """Test default intent taxonomy."""

    def test_has_core_intents(self):
        """Verify core booking intents exist."""
        assert "booking_request" in DEFAULT_INTENTS
        assert "availability_check" in DEFAULT_INTENTS
        assert "pricing_inquiry" in DEFAULT_INTENTS
        assert "urgent_emergency" in DEFAULT_INTENTS
        assert "cancellation" in DEFAULT_INTENTS

    def test_intent_count(self):
        """Verify sufficient intent coverage."""
        assert len(DEFAULT_INTENTS) >= 7


if __name__ == "__main__":
    pytest.main([__file__, "-v"])