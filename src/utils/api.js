/**
 * API utilities for backend communication
 */

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000';

/**
 * Verify a document by uploading it to the backend
 * @param {File} file - The document file to verify
 * @returns {Promise} Result with original and official images and verdict
 */
export const verifyDocument = async (file) => {
  const formData = new FormData();
  formData.append('file', file);

  try {
    const response = await fetch(`${API_BASE_URL}/api/verify`, {
      method: 'POST',
      body: formData,
      timeout: 30000 // 30 second timeout
    });

    if (!response.ok) {
      throw new Error(`API error: ${response.status}`);
    }

    const data = await response.json();
    
    return {
      originalImages: data.originalImages || [],
      officialImages: data.officialImages || [],
      verdict: data.verdict
    };
  } catch (error) {
    console.error('API call failed:', error);
    throw error;
  }
};

/**
 * Get verification history for a user
 * @returns {Promise<Array>} Array of verification records
 */
export const getVerificationHistory = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/api/history`, {
      method: 'GET'
    });

    if (!response.ok) {
      throw new Error(`API error: ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    console.error('Failed to fetch history:', error);
    throw error;
  }
};
