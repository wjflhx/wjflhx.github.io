import pytest
import base64
from io import BytesIO
from pathlib import Path
from unittest.mock import Mock, MagicMock, patch
from fastapi import UploadFile

from app.document_service import (
    DocumentVerificationService,
    extract_text_from_file,
    file_to_base64,
    load_fixture_reference
)
from app.ai_comparison import AIComparator, AIComparisonResult, set_comparator, PlaceholderComparator
from app.schemas import VerifyResponse


@pytest.fixture
def mock_upload_file():
    """Create a mock UploadFile for testing."""
    content = b"Test document content"
    file = Mock(spec=UploadFile)
    file.filename = "test.txt"
    file.file = BytesIO(content)
    file.read = Mock(return_value=content)
    file.file.read = Mock(return_value=content)
    file.file.seek = Mock()
    return file


@pytest.fixture
def mock_binary_upload_file():
    """Create a mock binary UploadFile for testing."""
    content = b"Binary content\x00\x01\x02"
    file = Mock(spec=UploadFile)
    file.filename = "test.bin"
    file.file = BytesIO(content)
    file.read = Mock(return_value=content)
    file.file.read = Mock(return_value=content)
    file.file.seek = Mock()
    return file


@pytest.fixture
def verification_service():
    """Create a DocumentVerificationService instance."""
    return DocumentVerificationService()


class TestExtractTextFromFile:
    """Test suite for extract_text_from_file function."""

    def test_extract_text_from_txt_file(self, mock_upload_file):
        """Test extracting text from a .txt file."""
        mock_upload_file.filename = "document.txt"
        mock_upload_file.file.read = Mock(return_value=b"Test content")

        result = extract_text_from_file(mock_upload_file)
        assert result == "Test content"

    def test_extract_text_from_pdf_file(self, mock_upload_file):
        """Test extracting text from a .pdf file."""
        mock_upload_file.filename = "document.pdf"
        mock_upload_file.file.read = Mock(return_value=b"PDF content")

        result = extract_text_from_file(mock_upload_file)
        assert result == "PDF content"

    def test_unsupported_file_format(self, mock_upload_file):
        """Test that unsupported formats raise ValueError."""
        mock_upload_file.filename = "document.doc"

        with pytest.raises(ValueError, match="Unsupported file format"):
            extract_text_from_file(mock_upload_file)

    def test_file_with_no_extension(self, mock_upload_file):
        """Test file with no extension."""
        mock_upload_file.filename = "document"

        with pytest.raises(ValueError, match="Unsupported file format"):
            extract_text_from_file(mock_upload_file)

    def test_unicode_file_content(self, mock_upload_file):
        """Test extracting unicode content from file."""
        unicode_content = "Test with unicode: 你好 مرحبا".encode('utf-8')
        mock_upload_file.filename = "document.txt"
        mock_upload_file.file.read = Mock(return_value=unicode_content)

        result = extract_text_from_file(mock_upload_file)
        assert "你好" in result
        assert "مرحبا" in result

    def test_invalid_utf8_file(self, mock_upload_file):
        """Test that invalid UTF-8 raises ValueError."""
        mock_upload_file.filename = "document.txt"
        # Invalid UTF-8 sequence
        mock_upload_file.file.read = Mock(return_value=b'\x80\x81\x82')

        with pytest.raises(ValueError, match="Could not decode"):
            extract_text_from_file(mock_upload_file)

    def test_file_without_filename(self, mock_upload_file):
        """Test that file without filename raises ValueError."""
        mock_upload_file.filename = None

        with pytest.raises(ValueError, match="no filename"):
            extract_text_from_file(mock_upload_file)


class TestFileToBase64:
    """Test suite for file_to_base64 function."""

    def test_convert_file_to_base64(self, mock_upload_file):
        """Test converting a file to base64."""
        result = file_to_base64(mock_upload_file)

        # Decode and verify
        decoded = base64.b64decode(result)
        assert decoded == b"Test document content"

    def test_base64_is_string(self, mock_upload_file):
        """Test that result is a string."""
        result = file_to_base64(mock_upload_file)
        assert isinstance(result, str)

    def test_file_position_reset(self, mock_upload_file):
        """Test that file position is reset after conversion."""
        file_to_base64(mock_upload_file)
        # Verify seek was called to reset position
        mock_upload_file.file.seek.assert_called()


class TestLoadFixtureReference:
    """Test suite for load_fixture_reference function."""

    def test_load_existing_fixture(self):
        """Test loading an existing fixture."""
        result = load_fixture_reference("CERT001")
        assert "CERT001" in result or "Certificate" in result

    def test_load_nonexistent_fixture(self):
        """Test loading a nonexistent fixture returns default."""
        result = load_fixture_reference("NONEXISTENT")
        assert "NONEXISTENT" in result

    def test_fixture_is_string(self):
        """Test that loaded fixture is a string."""
        result = load_fixture_reference("CERT001")
        assert isinstance(result, str)
        assert len(result) > 0


class TestDocumentVerificationService:
    """Test suite for DocumentVerificationService."""

    def test_verify_with_fixture_reference(self, verification_service, mock_upload_file):
        """Test verification using fixture reference."""
        response = verification_service.verify(
            original_file=mock_upload_file,
            certificate_number="CERT001",
            source_url="http://example.com/doc"
        )

        assert isinstance(response, VerifyResponse)
        assert response.verdict in ["match", "mismatch", "inconclusive"]
        assert 0 <= response.match_probability <= 1
        assert 0 <= response.confidence <= 1
        assert response.original_document_url.startswith("data:text/plain;base64,")
        assert response.reference_document_url.startswith("data:text/plain;base64,")
        assert response.request_timestamp is not None
        assert response.processing_timestamp is not None
        assert response.processing_time_ms >= 0

    def test_verify_with_reference_file(self, verification_service, mock_upload_file):
        """Test verification with uploaded reference file."""
        reference_file = Mock(spec=UploadFile)
        reference_file.filename = "reference.txt"
        reference_file.file = BytesIO(b"Reference content")
        reference_file.file.read = Mock(return_value=b"Reference content")
        reference_file.file.seek = Mock()

        response = verification_service.verify(
            original_file=mock_upload_file,
            certificate_number="CERT002",
            reference_file=reference_file
        )

        assert isinstance(response, VerifyResponse)
        assert response.verdict in ["match", "mismatch", "inconclusive"]

    def test_verify_timestamps(self, verification_service, mock_upload_file):
        """Test that processing timestamps are correctly set."""
        response = verification_service.verify(
            original_file=mock_upload_file,
            certificate_number="CERT001"
        )

        assert response.processing_timestamp >= response.request_timestamp
        assert response.processing_time_ms >= 0

    def test_verify_with_invalid_file(self, verification_service, mock_upload_file):
        """Test verification with invalid file format."""
        mock_upload_file.filename = "document.exe"

        with pytest.raises(ValueError, match="Unsupported file format"):
            verification_service.verify(
                original_file=mock_upload_file,
                certificate_number="CERT001"
            )

    def test_determine_verdict_high_match(self):
        """Test verdict determination for high match probability."""
        verdict = DocumentVerificationService._determine_verdict(0.85, 0.9)
        assert verdict == "match"

    def test_determine_verdict_low_match(self):
        """Test verdict determination for low match probability."""
        verdict = DocumentVerificationService._determine_verdict(0.2, 0.9)
        assert verdict == "mismatch"

    def test_determine_verdict_low_confidence(self):
        """Test verdict determination for low confidence."""
        verdict = DocumentVerificationService._determine_verdict(0.5, 0.3)
        assert verdict == "inconclusive"

    def test_determine_verdict_medium_match(self):
        """Test verdict determination for medium match probability."""
        verdict = DocumentVerificationService._determine_verdict(0.5, 0.9)
        assert verdict == "inconclusive"

    def test_determine_verdict_boundary_high_match(self):
        """Test verdict determination at high match boundary."""
        verdict = DocumentVerificationService._determine_verdict(0.75, 0.9)
        assert verdict == "match"

    def test_determine_verdict_boundary_low_match(self):
        """Test verdict determination at low match boundary."""
        verdict = DocumentVerificationService._determine_verdict(0.25, 0.9)
        assert verdict == "mismatch"

    def test_verify_creates_valid_response_schema(self, verification_service, mock_upload_file):
        """Test that response is valid according to schema."""
        response = verification_service.verify(
            original_file=mock_upload_file,
            certificate_number="CERT001"
        )

        # All required fields should be present
        assert hasattr(response, 'verdict')
        assert hasattr(response, 'match_probability')
        assert hasattr(response, 'confidence')
        assert hasattr(response, 'notes')
        assert hasattr(response, 'original_document_url')
        assert hasattr(response, 'reference_document_url')
        assert hasattr(response, 'request_timestamp')
        assert hasattr(response, 'processing_timestamp')
        assert hasattr(response, 'processing_time_ms')

    def test_verify_custom_comparator(self, verification_service, mock_upload_file):
        """Test that custom comparator is used if set."""
        class TestComparator(AIComparator):
            def compare(self, original_text: str, reference_text: str) -> AIComparisonResult:
                return AIComparisonResult(
                    match_probability=0.555,
                    confidence=0.777,
                    notes="Test comparator"
                )

        original_comparator = None
        try:
            from app.ai_comparison import get_comparator
            original_comparator = get_comparator()
            set_comparator(TestComparator())

            response = verification_service.verify(
                original_file=mock_upload_file,
                certificate_number="CERT001"
            )

            assert response.match_probability == 0.555
            assert response.confidence == 0.777
        finally:
            if original_comparator:
                set_comparator(original_comparator)
