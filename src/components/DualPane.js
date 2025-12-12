import React from 'react';
import '../styles/DualPane.css';

const DualPane = ({ originalImages, officialImages }) => {
  return (
    <div className="dual-pane-container">
      <div className="pane left-pane">
        <div className="pane-header">
          <h2>Original Document</h2>
        </div>
        <div className="pane-content">
          {originalImages && originalImages.length > 0 ? (
            <div className="image-gallery">
              {originalImages.map((image, index) => (
                <div key={index} className="image-item">
                  <img 
                    src={image.src} 
                    alt={image.alt || `Original document page ${index + 1}`}
                    className="gallery-image"
                  />
                </div>
              ))}
            </div>
          ) : (
            <div className="empty-state">
              <p>No original document images</p>
            </div>
          )}
        </div>
      </div>

      <div className="divider"></div>

      <div className="pane right-pane">
        <div className="pane-header">
          <h2>Official Source</h2>
        </div>
        <div className="pane-content">
          {officialImages && officialImages.length > 0 ? (
            <div className="image-gallery">
              {officialImages.map((image, index) => (
                <div key={index} className="image-item">
                  <img 
                    src={image.src} 
                    alt={image.alt || `Official source page ${index + 1}`}
                    className="gallery-image"
                  />
                </div>
              ))}
            </div>
          ) : (
            <div className="empty-state">
              <p>No official source images</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default DualPane;
