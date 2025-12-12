from datetime import datetime, UTC
from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.responses import JSONResponse

from app.logger import logger
from app.schemas import VerifyRequest, VerifyResponse, ErrorResponse
from app.document_service import DocumentVerificationService

app = FastAPI(
    title="Document Verification API",
    description="API for verifying documents using AI comparison",
    version="1.0.0"
)

# Initialize the verification service
verification_service = DocumentVerificationService()


@app.post("/verify", response_model=VerifyResponse)
async def verify(
    original_file: UploadFile = File(..., description="Original document to verify"),
    certificate_number: str = Form(..., description="Certificate number"),
    source_url: str = Form(None, description="Optional source URL"),
    reference_file: UploadFile = File(None, description="Optional reference document")
) -> VerifyResponse:
    """
    Verify an original document against reference data using AI comparison.

    This endpoint accepts:
    - original_file: The document to verify
    - certificate_number: Identifier for the document
    - source_url: Optional URL of the document source
    - reference_file: Optional reference document (if not provided, a fixture is used)

    Returns:
    - verdict: Overall verdict (match, mismatch, inconclusive)
    - match_probability: Probability of match (0-1)
    - confidence: Confidence in the result (0-1)
    - notes: Analysis notes
    - Asset URLs for displaying both documents
    - Processing timestamps
    """
    logger.info(
        f"Received /verify request for certificate {certificate_number} "
        f"with source_url={source_url}"
    )

    try:
        # Validate inputs
        if not original_file:
            logger.warning("Missing original_file in request")
            raise HTTPException(status_code=400, detail="original_file is required")

        if not certificate_number:
            logger.warning("Missing certificate_number in request")
            raise HTTPException(status_code=400, detail="certificate_number is required")

        # Perform verification
        result = verification_service.verify(
            original_file=original_file,
            certificate_number=certificate_number,
            source_url=source_url,
            reference_file=reference_file
        )

        return result

    except ValueError as e:
        logger.error(f"Validation error: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error in /verify endpoint: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail="Internal server error during verification")


@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Handle HTTP exceptions with structured error response."""
    error_response = ErrorResponse(
        error=str(exc.detail),
        detail=None,
        timestamp=datetime.now(UTC)
    )
    logger.error(f"HTTP Exception: {exc.status_code} - {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content=error_response.model_dump(mode='json')
    )


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "timestamp": datetime.now(UTC).isoformat()}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
