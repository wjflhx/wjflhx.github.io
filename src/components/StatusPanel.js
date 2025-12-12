import React from 'react';
import '../styles/StatusPanel.css';

const StatusPanel = ({ status, verdict, onReset }) => {
  const getStatusLabel = () => {
    switch (status) {
      case 'uploading':
        return 'Uploading...';
      case 'processing':
        return 'Processing...';
      case 'completed':
        return 'Verification Complete';
      default:
        return 'Ready';
    }
  };

  const getVerdictBadge = () => {
    if (verdict === null) {
      return null;
    }
    return verdict ? (
      <div className="verdict-badge pass" role="status" aria-label="Verification passed">
        <span className="verdict-icon">✅</span>
        <span className="verdict-text">Authentic</span>
      </div>
    ) : (
      <div className="verdict-badge fail" role="status" aria-label="Verification failed">
        <span className="verdict-icon">❌</span>
        <span className="verdict-text">Not Authentic</span>
      </div>
    );
  };

  return (
    <div className="status-panel">
      <div className="status-content">
        <div className="status-left">
          <div className="status-indicator">
            <div className={`status-dot ${status === 'idle' ? 'idle' : status === 'uploading' || status === 'processing' ? 'loading' : 'completed'}`}></div>
            <div className="status-text-group">
              <p className="status-label">Status</p>
              <p className="status-value">{getStatusLabel()}</p>
            </div>
          </div>
        </div>

        <div className="status-center">
          {getVerdictBadge()}
        </div>

        <div className="status-right">
          {status === 'completed' && (
            <button 
              className="reset-button"
              onClick={onReset}
              aria-label="Reset and verify another certificate"
            >
              Verify Another
            </button>
          )}
        </div>
      </div>
    </div>
  );
};

export default StatusPanel;
