import React from 'react';
import '../styles/UploadSection.css';

const UploadSection = ({ onUploadClick, onVerifyClick, uploadedFile, error }) => {
  return (
    <div className="upload-section">
      <div className="upload-card">
        <h1 className="upload-title">Certificate Verification</h1>
        <p className="upload-subtitle">
          Upload your certificate to verify its authenticity
        </p>

        <div className="upload-area" onClick={onUploadClick} role="button" tabIndex={0}>
          <div className="upload-icon">📄</div>
          <h2 className="upload-prompt">Click to upload or drag and drop</h2>
          <p className="upload-hint">PNG, JPG, GIF up to 10MB</p>
        </div>

        {uploadedFile && (
          <div className="file-preview">
            <div className="file-info">
              <span className="file-name">{uploadedFile.name}</span>
              <span className="file-size">
                {(uploadedFile.size / 1024 / 1024).toFixed(2)} MB
              </span>
            </div>
            <div className="file-preview-image">
              <img 
                src={URL.createObjectURL(uploadedFile)} 
                alt="Preview" 
                className="preview-img"
              />
            </div>
          </div>
        )}

        {error && (
          <div className="error-message" role="alert">
            {error}
          </div>
        )}

        <button
          className="verify-button"
          onClick={onVerifyClick}
          disabled={!uploadedFile}
          aria-label="Verify certificate"
        >
          Verify Certificate
        </button>
      </div>
    </div>
  );
};

export default UploadSection;
