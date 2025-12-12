from abc import ABC, abstractmethod
from app.schemas import AIComparisonResult


class AIComparator(ABC):
    """Abstract base class for AI comparison implementations."""

    @abstractmethod
    def compare(self, original_text: str, reference_text: str) -> AIComparisonResult:
        """
        Compare two documents using AI.

        Args:
            original_text: Text from the original document
            reference_text: Text from the reference document

        Returns:
            AIComparisonResult with match probability, confidence, and notes
        """
        pass


class PlaceholderComparator(AIComparator):
    """Placeholder implementation of AI comparison for MVP."""

    def compare(self, original_text: str, reference_text: str) -> AIComparisonResult:
        """
        Performs a simple text-based comparison.
        
        This is a placeholder implementation. In production, this would be
        replaced with actual ML/AI comparison logic.
        """
        # Check if both documents are empty
        if not original_text and not reference_text:
            return AIComparisonResult(
                match_probability=1.0,
                confidence=1.0,
                notes="Both documents are empty"
            )

        # If only one is empty, no match
        if not original_text or not reference_text:
            return AIComparisonResult(
                match_probability=0.0,
                confidence=1.0,
                notes="One or both documents are empty"
            )

        # Simple character matching logic for MVP
        original_chars = set(original_text.lower())
        reference_chars = set(reference_text.lower())
        
        intersection = len(original_chars & reference_chars)
        union = len(original_chars | reference_chars)
        
        # Calculate Jaccard similarity as a simple proxy for match probability
        match_probability = intersection / union if union > 0 else 0.0
        
        # Confidence based on document length
        avg_length = (len(original_text) + len(reference_text)) / 2
        confidence = min(1.0, avg_length / 1000) if avg_length > 0 else 0.5
        
        return AIComparisonResult(
            match_probability=match_probability,
            confidence=confidence,
            notes=f"Placeholder comparison: {intersection} common characters out of {union} total unique characters"
        )


# Global instance of the comparator (can be replaced with different implementation)
_comparator: AIComparator = PlaceholderComparator()


def set_comparator(comparator: AIComparator) -> None:
    """Set a custom AI comparator implementation."""
    global _comparator
    _comparator = comparator


def get_comparator() -> AIComparator:
    """Get the current AI comparator implementation."""
    return _comparator
