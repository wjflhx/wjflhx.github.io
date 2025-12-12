import React, { useState, useRef, useCallback } from 'react';
import '../styles/DualViewerUI.css';
import UploadSection from './UploadSection';
import DualPane from './DualPane';
import StatusPanel from './StatusPanel';
import { getMockData } from '../utils/mockData';
import { verifyDocument } from '../utils/api';

const DualViewerUI = () => {
  const [status, setStatus] = useState('idle'); // idle, uploading, processing, completed
  const [uploadedFile, setUploadedFile] = useState(null);
  const [originalImages, setOriginalImages] = useState([]);
  const [officialImages, setOfficialImages] = useState([]);
  const [verdict, setVerdict] = useState(null); // null, true (pass), false (fail)
  const [error, setError] = useState(null);
  const fileInputRef = useRef(null);

  const handleFileSelect = useCallback((file) => {
    if (file && file.type.startsWith('image/')) {
      setUploadedFile(file);
      setError(null);
    } else {
      setError('Please select a valid image file');
    }
  }, []);

  const handleUploadClick = useCallback(() => {
    fileInputRef.current?.click();
  }, []);

  const handleFileChange = useCallback((event) => {
    const file = event.target.files?.[0];
    if (file) {
      handleFileSelect(file);
    }
  }, [handleFileSelect]);

  const handleVerifyClick = useCallback(async () => {
    if (!uploadedFile) {
      setError('Please upload a certificate first');
      return;
    }

    setStatus('uploading');
    setError(null);

    try {
      // Simulate upload delay
      await new Promise(resolve => setTimeout(resolve, 800));
      setStatus('processing');

      // Attempt to verify with backend
      const result = await verifyDocument(uploadedFile);
      
      setOriginalImages(result.originalImages || []);
      setOfficialImages(result.officialImages || []);
      setVerdict(result.verdict);
      setStatus('completed');
    } catch (err) {
      // Use mock data when backend is unreachable
      console.warn('Backend unreachable, using mock data:', err);
      const mockResult = getMockData();
      
      setOriginalImages(mockResult.originalImages);
      setOfficialImages(mockResult.officialImages);
      setVerdict(mockResult.verdict);
      setStatus('completed');
    }
  }, [uploadedFile]);

  const handleReset = useCallback(() => {
    setStatus('idle');
    setUploadedFile(null);
    setOriginalImages([]);
    setOfficialImages([]);
    setVerdict(null);
    setError(null);
    if (fileInputRef.current) {
      fileInputRef.current.value = '';
    }
  }, []);

  return (
    <div className="dual-viewer-container">
      <div className="content-wrapper">
        {status === 'idle' && (
          <UploadSection
            onUploadClick={handleUploadClick}
            onVerifyClick={handleVerifyClick}
            uploadedFile={uploadedFile}
            error={error}
          />
        )}
        
        {(status === 'uploading' || status === 'processing' || status === 'completed') && (
          <>
            <StatusPanel
              status={status}
              verdict={verdict}
              onReset={handleReset}
            />
            {status === 'completed' && (
              <DualPane
                originalImages={originalImages}
                officialImages={officialImages}
              />
            )}
            {(status === 'uploading' || status === 'processing') && (
              <div className="processing-container">
                <div className="spinner"></div>
                <p className="processing-text">
                  {status === 'uploading' ? 'Uploading certificate...' : 'Processing document...'}
                </p>
              </div>
            )}
          </>
        )}
      </div>

      <input
        ref={fileInputRef}
        type="file"
        accept="image/*"
        onChange={handleFileChange}
        style={{ display: 'none' }}
        aria-label="Upload certificate file"
      />
    </div>
  );
};

export default DualViewerUI;
