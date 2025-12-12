#!/usr/bin/env python
"""
Example usage of the Document Verification API.

This script demonstrates how to use the FastAPI /verify endpoint
to verify documents against reference data.
"""

import requests
import json
from pathlib import Path


def example_basic_verification():
    """Basic verification example using fixture reference."""
    print("=" * 60)
    print("Example 1: Basic Verification with Fixture Reference")
    print("=" * 60)

    # Create a test document
    with open("/tmp/test_document.txt", "w") as f:
        f.write("Test document for verification purposes")

    # Prepare the request
    with open("/tmp/test_document.txt", "rb") as f:
        files = {
            "original_file": ("test_document.txt", f, "text/plain"),
        }
        data = {
            "certificate_number": "CERT001",
            "source_url": "http://example.com/document"
        }

        # Send the request
        response = requests.post("http://localhost:8000/verify", files=files, data=data)

    if response.status_code == 200:
        result = response.json()
        print("\nVerification Result:")
        print(f"  Verdict: {result['verdict']}")
        print(f"  Match Probability: {result['match_probability']:.2%}")
        print(f"  Confidence: {result['confidence']:.2%}")
        print(f"  Notes: {result['notes']}")
        print(f"  Processing Time: {result['processing_time_ms']:.2f}ms")
    else:
        print(f"\nError: {response.status_code}")
        print(response.json())


def example_verification_with_reference():
    """Verification example with uploaded reference file."""
    print("\n" + "=" * 60)
    print("Example 2: Verification with Uploaded Reference File")
    print("=" * 60)

    # Create test documents
    with open("/tmp/original.txt", "w") as f:
        f.write("This is the original document content")

    with open("/tmp/reference.txt", "w") as f:
        f.write("This is the reference document content")

    # Prepare the request
    with open("/tmp/original.txt", "rb") as orig, open("/tmp/reference.txt", "rb") as ref:
        files = {
            "original_file": ("original.txt", orig, "text/plain"),
            "reference_file": ("reference.txt", ref, "text/plain"),
        }
        data = {
            "certificate_number": "CERT002"
        }

        # Send the request
        response = requests.post("http://localhost:8000/verify", files=files, data=data)

    if response.status_code == 200:
        result = response.json()
        print("\nVerification Result:")
        print(f"  Verdict: {result['verdict']}")
        print(f"  Match Probability: {result['match_probability']:.2%}")
        print(f"  Confidence: {result['confidence']:.2%}")
        print(f"  Processing Time: {result['processing_time_ms']:.2f}ms")
    else:
        print(f"\nError: {response.status_code}")
        print(response.json())


def example_health_check():
    """Health check endpoint example."""
    print("\n" + "=" * 60)
    print("Example 3: Health Check")
    print("=" * 60)

    response = requests.get("http://localhost:8000/health")

    if response.status_code == 200:
        result = response.json()
        print(f"\nHealth Status: {result['status']}")
        print(f"Timestamp: {result['timestamp']}")
    else:
        print(f"\nError: {response.status_code}")
        print(response.json())


def example_error_handling():
    """Error handling example with missing required field."""
    print("\n" + "=" * 60)
    print("Example 4: Error Handling (Missing Required Field)")
    print("=" * 60)

    # Missing certificate_number
    data = {}
    response = requests.post("http://localhost:8000/verify", data=data)

    print(f"\nHTTP Status Code: {response.status_code}")
    print("Response:")
    print(json.dumps(response.json(), indent=2))


if __name__ == "__main__":
    print("Document Verification API - Usage Examples\n")
    print("NOTE: These examples assume the API is running at http://localhost:8000")
    print("Start the server with: python -m uvicorn app.main:app --reload\n")

    try:
        # Run examples
        example_basic_verification()
        example_verification_with_reference()
        example_health_check()
        example_error_handling()

        print("\n" + "=" * 60)
        print("All examples completed successfully!")
        print("=" * 60)

    except requests.exceptions.ConnectionError:
        print("\nError: Could not connect to the API.")
        print("Make sure the server is running on http://localhost:8000")
        print("\nStart the server with:")
        print("  python -m uvicorn app.main:app --reload")
    except Exception as e:
        print(f"\nError: {e}")
