/**
 * Mock data for testing when backend is unavailable
 */

const createMockImage = (text, width = 400, height = 500) => {
  const canvas = document.createElement('canvas');
  canvas.width = width;
  canvas.height = height;
  const ctx = canvas.getContext('2d');
  
  // Background
  ctx.fillStyle = '#ffffff';
  ctx.fillRect(0, 0, width, height);
  
  // Border
  ctx.strokeStyle = '#cccccc';
  ctx.lineWidth = 2;
  ctx.strokeRect(10, 10, width - 20, height - 20);
  
  // Text
  ctx.fillStyle = '#333333';
  ctx.font = 'bold 24px Arial';
  ctx.textAlign = 'center';
  ctx.fillText(text, width / 2, height / 2);
  
  // Additional details
  ctx.font = '14px Arial';
  ctx.fillStyle = '#666666';
  ctx.fillText('Mock Document', width / 2, height / 2 + 40);
  
  return canvas.toDataURL('image/png');
};

export const getMockData = () => {
  return {
    originalImages: [
      {
        src: createMockImage('Original Certificate - Page 1'),
        alt: 'Original certificate page 1'
      },
      {
        src: createMockImage('Original Certificate - Page 2'),
        alt: 'Original certificate page 2'
      }
    ],
    officialImages: [
      {
        src: createMockImage('Official Source - Page 1'),
        alt: 'Official source page 1'
      },
      {
        src: createMockImage('Official Source - Page 2'),
        alt: 'Official source page 2'
      }
    ],
    verdict: true // Pass verification
  };
};

export const getMockFailData = () => {
  return {
    originalImages: [
      {
        src: createMockImage('Original Certificate - Failed'),
        alt: 'Original certificate'
      }
    ],
    officialImages: [
      {
        src: createMockImage('Official Source - Failed'),
        alt: 'Official source'
      }
    ],
    verdict: false // Fail verification
  };
};
