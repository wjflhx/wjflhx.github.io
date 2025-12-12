from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class AIComparisonResult(BaseModel):
    match_probability: float = Field(..., ge=0, le=1, description="Match probability between 0 and 1")
    confidence: float = Field(..., ge=0, le=1, description="Confidence score between 0 and 1")
    notes: str = Field(..., description="Textual notes about the comparison")


class VerifyRequest(BaseModel):
    certificate_number: str = Field(..., description="Certificate number for the document")
    source_url: Optional[str] = Field(None, description="Source URL of the document")


class VerifyResponse(BaseModel):
    verdict: str = Field(..., description="Verdict: 'match', 'mismatch', or 'inconclusive'")
    match_probability: float = Field(..., ge=0, le=1, description="Match probability between 0 and 1")
    confidence: float = Field(..., ge=0, le=1, description="Confidence in the result")
    notes: str = Field(..., description="Textual analysis notes")
    original_document_url: str = Field(..., description="URL or base64 of original document")
    reference_document_url: str = Field(..., description="URL or base64 of reference document")
    request_timestamp: datetime = Field(..., description="When the request was received")
    processing_timestamp: datetime = Field(..., description="When processing completed")
    processing_time_ms: float = Field(..., description="Processing time in milliseconds")


class ErrorResponse(BaseModel):
    error: str = Field(..., description="Error message")
    detail: Optional[str] = Field(None, description="Additional error details")
    timestamp: datetime = Field(..., description="When the error occurred")
