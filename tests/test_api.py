import pytest
from fastapi.testclient import TestClient
from io import BytesIO
from app.main import app


@pytest.fixture
def client():
    """Create a test client."""
    return TestClient(app)


class TestVerifyEndpoint:
    """Test suite for the /verify endpoint."""

    def test_verify_success(self, client):
        """Test successful verification."""
        files = {
            'original_file': ('test.txt', BytesIO(b'Original document content'), 'text/plain'),
        }
        data = {
            'certificate_number': 'CERT001',
            'source_url': 'http://example.com/doc'
        }

        response = client.post('/verify', files=files, data=data)
        
        assert response.status_code == 200
        result = response.json()
        assert 'verdict' in result
        assert 'match_probability' in result
        assert 'confidence' in result
        assert 'notes' in result
        assert 'original_document_url' in result
        assert 'reference_document_url' in result
        assert 'request_timestamp' in result
        assert 'processing_timestamp' in result
        assert 'processing_time_ms' in result

    def test_verify_with_reference_file(self, client):
        """Test verification with reference file."""
        files = {
            'original_file': ('original.txt', BytesIO(b'Original content'), 'text/plain'),
            'reference_file': ('reference.txt', BytesIO(b'Reference content'), 'text/plain'),
        }
        data = {
            'certificate_number': 'CERT001',
        }

        response = client.post('/verify', files=files, data=data)
        
        assert response.status_code == 200
        result = response.json()
        assert result['verdict'] in ['match', 'mismatch', 'inconclusive']

    def test_verify_missing_original_file(self, client):
        """Test verification without original file."""
        data = {
            'certificate_number': 'CERT001',
        }

        response = client.post('/verify', data=data)
        
        assert response.status_code == 422  # Validation error

    def test_verify_missing_certificate_number(self, client):
        """Test verification without certificate number."""
        files = {
            'original_file': ('test.txt', BytesIO(b'Content'), 'text/plain'),
        }

        response = client.post('/verify', files=files)
        
        assert response.status_code == 422  # Validation error

    def test_verify_with_long_document(self, client):
        """Test verification with a longer document."""
        content = "Test content " * 500  # Create a longer document
        files = {
            'original_file': ('test.txt', BytesIO(content.encode()), 'text/plain'),
        }
        data = {
            'certificate_number': 'CERT_LONG',
        }

        response = client.post('/verify', files=files, data=data)
        
        assert response.status_code == 200
        result = response.json()
        assert 0 <= result['confidence'] <= 1

    def test_verify_response_timestamps(self, client):
        """Test that response includes proper timestamps."""
        files = {
            'original_file': ('test.txt', BytesIO(b'Content'), 'text/plain'),
        }
        data = {
            'certificate_number': 'CERT001',
        }

        response = client.post('/verify', files=files, data=data)
        
        assert response.status_code == 200
        result = response.json()
        assert result['request_timestamp'] is not None
        assert result['processing_timestamp'] is not None
        assert result['processing_time_ms'] >= 0

    def test_verify_response_urls(self, client):
        """Test that response includes document URLs."""
        files = {
            'original_file': ('test.txt', BytesIO(b'Content'), 'text/plain'),
        }
        data = {
            'certificate_number': 'CERT001',
        }

        response = client.post('/verify', files=files, data=data)
        
        assert response.status_code == 200
        result = response.json()
        assert result['original_document_url'].startswith('data:')
        assert result['reference_document_url'].startswith('data:')

    def test_verify_unsupported_file_format(self, client):
        """Test verification with unsupported file format."""
        files = {
            'original_file': ('test.exe', BytesIO(b'Binary content'), 'application/octet-stream'),
        }
        data = {
            'certificate_number': 'CERT001',
        }

        response = client.post('/verify', files=files, data=data)
        
        assert response.status_code == 400


class TestHealthEndpoint:
    """Test suite for the /health endpoint."""

    def test_health_check(self, client):
        """Test health check endpoint."""
        response = client.get('/health')
        
        assert response.status_code == 200
        result = response.json()
        assert result['status'] == 'healthy'
        assert 'timestamp' in result
