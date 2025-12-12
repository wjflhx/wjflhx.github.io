import pytest
from app.ai_comparison import (
    PlaceholderComparator,
    get_comparator,
    set_comparator,
    AIComparator,
    AIComparisonResult
)


class TestPlaceholderComparator:
    """Test suite for the placeholder AI comparator."""

    def test_compare_identical_documents(self):
        """Test comparison of identical documents."""
        comparator = PlaceholderComparator()
        text = "This is a test document with some content"
        result = comparator.compare(text, text)

        assert result.match_probability == 1.0
        assert result.confidence > 0
        assert isinstance(result.notes, str)

    def test_compare_different_documents(self):
        """Test comparison of completely different documents."""
        comparator = PlaceholderComparator()
        text1 = "Document A with unique content"
        text2 = "Document B with different content"
        result = comparator.compare(text1, text2)

        assert 0 <= result.match_probability <= 1
        assert 0 <= result.confidence <= 1
        assert isinstance(result.notes, str)

    def test_compare_empty_documents(self):
        """Test comparison when one document is empty."""
        comparator = PlaceholderComparator()
        result = comparator.compare("", "")

        assert result.match_probability == 1.0
        assert result.confidence == 1.0
        assert "empty" in result.notes.lower()

    def test_compare_with_empty_original(self):
        """Test comparison when original document is empty."""
        comparator = PlaceholderComparator()
        result = comparator.compare("", "reference content")

        assert result.match_probability == 0.0
        assert result.confidence == 1.0
        assert "empty" in result.notes.lower()

    def test_compare_with_empty_reference(self):
        """Test comparison when reference document is empty."""
        comparator = PlaceholderComparator()
        result = comparator.compare("original content", "")

        assert result.match_probability == 0.0
        assert result.confidence == 1.0
        assert "empty" in result.notes.lower()

    def test_compare_case_insensitive(self):
        """Test that comparison is case-insensitive."""
        comparator = PlaceholderComparator()
        text1 = "HELLO WORLD"
        text2 = "hello world"
        result = comparator.compare(text1, text2)

        assert result.match_probability == 1.0

    def test_compare_long_documents_confidence(self):
        """Test that confidence increases with longer documents."""
        comparator = PlaceholderComparator()
        long_text = "word " * 500  # 2500 characters

        result = comparator.compare(long_text, long_text)
        assert result.confidence == 1.0

    def test_compare_short_documents_confidence(self):
        """Test that confidence is lower for short documents."""
        comparator = PlaceholderComparator()
        result = comparator.compare("a", "a")

        assert 0 < result.confidence < 1

    def test_result_is_valid_schema(self):
        """Test that result matches AIComparisonResult schema."""
        comparator = PlaceholderComparator()
        result = comparator.compare("text1", "text2")

        assert isinstance(result, AIComparisonResult)
        assert hasattr(result, 'match_probability')
        assert hasattr(result, 'confidence')
        assert hasattr(result, 'notes')

    def test_match_probability_range(self):
        """Test that match probability is always in valid range."""
        comparator = PlaceholderComparator()
        test_cases = [
            ("", ""),
            ("a", "b"),
            ("test", "test"),
            ("The quick brown fox", "The slow brown fox"),
        ]

        for text1, text2 in test_cases:
            result = comparator.compare(text1, text2)
            assert 0 <= result.match_probability <= 1, \
                f"Invalid match probability for texts: '{text1}' vs '{text2}'"

    def test_confidence_range(self):
        """Test that confidence is always in valid range."""
        comparator = PlaceholderComparator()
        test_cases = [
            ("", ""),
            ("a", "b"),
            ("test", "test"),
            ("The quick brown fox", "The slow brown fox"),
        ]

        for text1, text2 in test_cases:
            result = comparator.compare(text1, text2)
            assert 0 <= result.confidence <= 1, \
                f"Invalid confidence for texts: '{text1}' vs '{text2}'"


class TestComparatorRegistry:
    """Test suite for the comparator registry functionality."""

    def test_get_default_comparator(self):
        """Test that default comparator is PlaceholderComparator."""
        comparator = get_comparator()
        assert isinstance(comparator, PlaceholderComparator)

    def test_set_custom_comparator(self):
        """Test that custom comparator can be set."""
        class CustomComparator(AIComparator):
            def compare(self, original_text: str, reference_text: str) -> AIComparisonResult:
                return AIComparisonResult(
                    match_probability=0.99,
                    confidence=0.95,
                    notes="Custom implementation"
                )

        custom = CustomComparator()
        set_comparator(custom)
        
        retrieved = get_comparator()
        assert isinstance(retrieved, CustomComparator)
        
        # Reset to default
        set_comparator(PlaceholderComparator())

    def test_custom_comparator_works(self):
        """Test that custom comparator is actually used."""
        class DeterministicComparator(AIComparator):
            def compare(self, original_text: str, reference_text: str) -> AIComparisonResult:
                return AIComparisonResult(
                    match_probability=0.42,
                    confidence=0.84,
                    notes="Deterministic result"
                )

        custom = DeterministicComparator()
        original_comparator = get_comparator()
        set_comparator(custom)

        try:
            result = get_comparator().compare("any", "text")
            assert result.match_probability == 0.42
            assert result.confidence == 0.84
            assert result.notes == "Deterministic result"
        finally:
            set_comparator(original_comparator)
