import base64
import io
import json
from pathlib import Path
from datetime import datetime, UTC
from typing import Tuple
from fastapi import UploadFile

from app.logger import logger
from app.schemas import AIComparisonResult, VerifyResponse
from app.ai_comparison import get_comparator


# Fixture data for MVP - can be replaced with actual data source
FIXTURE_DIR = Path(__file__).parent / "fixtures"


def load_fixture_reference(certificate_number: str) -> str:
    """
    Load reference document fixture for the given certificate number.
    
    For MVP, this returns a static fixture. In production, this would
    fetch from a database or external service.
    """
    fixture_file = FIXTURE_DIR / f"{certificate_number}.txt"
    if fixture_file.exists():
        with open(fixture_file, 'r') as f:
            return f.read()
    
    # Default fixture if specific certificate not found
    return f"Reference document for certificate {certificate_number}"


def extract_text_from_file(file: UploadFile) -> str:
    """Extract text content from an uploaded file."""
    if not file.filename:
        raise ValueError("File has no filename")
    
    file_extension = Path(file.filename).suffix.lower()
    
    # For MVP, we support text files
    if file_extension in ['.txt', '.pdf']:
        # For PDF, in production we'd use a PDF parser
        # For MVP, just read as text
        content = file.file.read()
        if isinstance(content, bytes):
            try:
                return content.decode('utf-8')
            except UnicodeDecodeError:
                raise ValueError(f"Could not decode file {file.filename} as UTF-8")
        return content
    
    raise ValueError(f"Unsupported file format: {file_extension}")


def file_to_base64(file: UploadFile) -> str:
    """Convert uploaded file to base64 encoding."""
    file.file.seek(0)
    file_content = file.file.read()
    file.file.seek(0)
    return base64.b64encode(file_content).decode('utf-8')


class DocumentVerificationService:
    """Service layer for document verification logic."""

    def verify(
        self,
        original_file: UploadFile,
        certificate_number: str,
        source_url: str = None,
        reference_file: UploadFile = None
    ) -> VerifyResponse:
        """
        Verify an original document against reference data.

        Args:
            original_file: Uploaded original document
            certificate_number: Certificate number for identification
            source_url: Optional source URL of the document
            reference_file: Optional uploaded reference file (else uses fixture)

        Returns:
            VerifyResponse with verification results
        """
        request_timestamp = datetime.now(UTC)
        
        logger.info(
            f"Starting verification for certificate {certificate_number} "
            f"(source_url={source_url})"
        )
        
        try:
            # Extract text from original document
            original_text = extract_text_from_file(original_file)
            logger.info(f"Extracted {len(original_text)} characters from original document")
            
            # Get reference document
            if reference_file:
                reference_text = extract_text_from_file(reference_file)
                logger.info(f"Extracted {len(reference_text)} characters from reference file")
            else:
                reference_text = load_fixture_reference(certificate_number)
                logger.info(f"Loaded fixture reference for certificate {certificate_number}")
            
            # Perform AI comparison
            comparator = get_comparator()
            ai_result = comparator.compare(original_text, reference_text)
            logger.info(
                f"AI comparison completed: match_probability={ai_result.match_probability}, "
                f"confidence={ai_result.confidence}"
            )
            
            # Determine verdict based on match probability and confidence
            verdict = self._determine_verdict(ai_result.match_probability, ai_result.confidence)
            
            # Prepare asset URLs/base64
            original_document_url = f"data:text/plain;base64,{file_to_base64(original_file)}"
            
            # For reference document, create a text representation
            reference_b64 = base64.b64encode(reference_text.encode('utf-8')).decode('utf-8')
            reference_document_url = f"data:text/plain;base64,{reference_b64}"
            
            processing_timestamp = datetime.now(UTC)
            processing_time_ms = (processing_timestamp - request_timestamp).total_seconds() * 1000
            
            response = VerifyResponse(
                verdict=verdict,
                match_probability=ai_result.match_probability,
                confidence=ai_result.confidence,
                notes=ai_result.notes,
                original_document_url=original_document_url,
                reference_document_url=reference_document_url,
                request_timestamp=request_timestamp,
                processing_timestamp=processing_timestamp,
                processing_time_ms=processing_time_ms
            )
            
            logger.info(
                f"Verification completed for certificate {certificate_number}: "
                f"verdict={verdict}, processing_time={processing_time_ms:.2f}ms"
            )
            
            return response
            
        except ValueError as e:
            logger.error(f"Validation error during verification: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error during verification: {str(e)}", exc_info=True)
            raise

    @staticmethod
    def _determine_verdict(match_probability: float, confidence: float) -> str:
        """
        Determine verdict based on match probability and confidence.

        Args:
            match_probability: Probability of match (0-1)
            confidence: Confidence in the result (0-1)

        Returns:
            Verdict string: 'match', 'mismatch', or 'inconclusive'
        """
        # If confidence is low, mark as inconclusive
        if confidence < 0.5:
            return "inconclusive"
        
        # If match probability is high, it's a match
        if match_probability > 0.7:
            return "match"
        
        # If match probability is low, it's a mismatch
        if match_probability < 0.3:
            return "mismatch"
        
        # Otherwise, it's inconclusive
        return "inconclusive"
