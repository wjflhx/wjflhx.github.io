# Document Verification API

A FastAPI-based REST API for verifying documents using AI comparison. This application accepts an original document and compares it against reference data to determine authenticity and match probability.

## Features

- **FastAPI `/verify` Endpoint**: Submit documents for verification
- **AI Comparison Service**: Pluggable AI comparison layer for easy model swapping
- **Flexible Reference Data**: Support for uploaded reference files or static fixtures
- **Comprehensive Response**: Returns match probability, confidence scores, and processing timestamps
- **Error Handling**: Graceful error handling with structured error responses
- **Request Logging**: All requests are logged for audit trails
- **Unit Tests**: Complete test coverage for the service layer and API

## Requirements

- Python 3.7+
- FastAPI 0.104.1
- Uvicorn 0.24.0
- Pydantic 2.5.0
- pytest 7.4.3

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Start the server:

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

View interactive API documentation:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### POST /verify

Verify a document against reference data.

**Request:**
- `original_file` (file, required): The document to verify
- `certificate_number` (string, required): Identifier for the document
- `source_url` (string, optional): URL source of the document
- `reference_file` (file, optional): Reference document to compare against (uses fixture if not provided)

**Response:**
```json
{
  "verdict": "match",
  "match_probability": 0.85,
  "confidence": 0.92,
  "notes": "Comparison analysis notes",
  "original_document_url": "data:text/plain;base64,...",
  "reference_document_url": "data:text/plain;base64,...",
  "request_timestamp": "2024-01-15T10:30:00",
  "processing_timestamp": "2024-01-15T10:30:01",
  "processing_time_ms": 1250.5
}
```

**Response Fields:**
- `verdict` (string): "match", "mismatch", or "inconclusive"
- `match_probability` (float): Probability of match between 0 and 1
- `confidence` (float): Confidence in the result between 0 and 1
- `notes` (string): Detailed analysis notes
- `original_document_url` (string): Base64-encoded original document
- `reference_document_url` (string): Base64-encoded reference document
- `request_timestamp` (datetime): When the request was received
- `processing_timestamp` (datetime): When processing completed
- `processing_time_ms` (float): Processing time in milliseconds

### GET /health

Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:00"
}
```

## Example Usage

### Using curl

```bash
curl -X POST http://localhost:8000/verify \
  -F "original_file=@document.txt" \
  -F "certificate_number=CERT001" \
  -F "source_url=http://example.com/doc"
```

### Using Python requests

```python
import requests

with open('document.txt', 'rb') as f:
    files = {
        'original_file': ('document.txt', f, 'text/plain'),
    }
    data = {
        'certificate_number': 'CERT001',
        'source_url': 'http://example.com/doc'
    }
    
    response = requests.post('http://localhost:8000/verify', files=files, data=data)
    result = response.json()
    print(f"Verdict: {result['verdict']}")
    print(f"Match Probability: {result['match_probability']}")
```

## Architecture

### Service Layer (`app/document_service.py`)

The `DocumentVerificationService` class handles the core verification logic:
- Extracts text from uploaded documents
- Loads reference data from fixtures or uploaded files
- Performs AI comparison using pluggable comparators
- Determines verdicts based on match probability and confidence
- Logs all operations

### AI Comparison Layer (`app/ai_comparison.py`)

The AI comparison layer uses an abstract base class `AIComparator` for flexibility:

**Interface:**
```python
class AIComparator(ABC):
    @abstractmethod
    def compare(self, original_text: str, reference_text: str) -> AIComparisonResult:
        pass
```

**Implementation Options:**
1. **PlaceholderComparator**: MVP implementation using character set similarity
2. **Custom Comparators**: Easily swap in ML/AI models by implementing the interface

**Switching Comparators:**
```python
from app.ai_comparison import set_comparator, CustomComparator

set_comparator(CustomComparator())
```

### API Layer (`app/main.py`)

FastAPI application with:
- Request validation and error handling
- Structured error responses
- Request logging
- Health check endpoint

### Schemas (`app/schemas.py`)

Pydantic models for request/response validation:
- `AIComparisonResult`: AI comparison output
- `VerifyRequest`: Request metadata
- `VerifyResponse`: Comprehensive response with all required data
- `ErrorResponse`: Structured error responses

## Testing

Run all tests:

```bash
pytest
```

Run specific test file:

```bash
pytest tests/test_document_service.py
```

Run with coverage:

```bash
pytest --cov=app --cov-report=html
```

### Test Suites

1. **test_ai_comparison.py**: AI comparison logic and comparator swapping
2. **test_document_service.py**: Service layer document verification
3. **test_api.py**: API endpoint integration tests

## Fixtures

Sample fixture data is stored in `app/fixtures/`:
- `CERT001.txt`: Example reference document

Add more fixtures by creating `.txt` files with the certificate number as the filename.

## Logging

All requests and operations are logged to stdout with timestamps and log levels:
- INFO: Request received, processing steps completed
- ERROR: Validation and processing errors
- Exception traces for unexpected errors

Log format: `%(asctime)s - %(name)s - %(levelname)s - %(message)s`

## Error Handling

The API handles errors gracefully:

- **400 Bad Request**: Missing required fields, unsupported file formats
- **500 Internal Server Error**: Unexpected server errors
- **422 Unprocessable Entity**: Validation errors in request data

All errors return a structured response:
```json
{
  "error": "Error message",
  "detail": "Additional details if available",
  "timestamp": "2024-01-15T10:30:00"
}
```

## Future Enhancements

1. **Database Integration**: Store verification results and audit logs
2. **ML Model Integration**: Replace placeholder comparator with trained models
3. **Image Document Support**: Add OCR for image-based documents
4. **PDF Support**: Full PDF text extraction and analysis
5. **Batch Processing**: Process multiple documents in a single request
6. **API Authentication**: Add API key or OAuth2 authentication
7. **Rate Limiting**: Implement request rate limiting
8. **Caching**: Cache fixture data and results for repeated requests

## License

Proprietary - All rights reserved
