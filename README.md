# Certificate Verification Dual Viewer

A modern React application for verifying certificate authenticity through a dual-pane interface.

## Features

- **Dual-Pane Layout**: View original and official source documents side-by-side
- **Independent Scrolling**: Each pane scrolls independently for detailed comparison
- **Single-Page Flow**: Seamless flow from upload → processing → result
- **Status Panel**: Real-time status indicators (idle, uploading, processing)
- **Verification Badge**: Visual verdict display (✅ Authentic / ❌ Not Authentic)
- **Mock Data Support**: Automatic fallback to mock data when backend is unavailable
- **Responsive Design**: Works on desktop and mobile devices
- **Accessibility**: Full keyboard navigation and screen reader support

## Project Structure

```
src/
├── components/
│   ├── DualViewerUI.js       # Main container component
│   ├── UploadSection.js       # File upload interface
│   ├── DualPane.js            # Two-column document viewer
│   └── StatusPanel.js         # Status and verdict display
├── styles/
│   ├── DualViewerUI.css
│   ├── UploadSection.css
│   ├── DualPane.css
│   ├── StatusPanel.css
│   └── DualPane.css
├── utils/
│   ├── mockData.js            # Mock data for offline mode
│   └── api.js                 # Backend API utilities
├── App.js
├── index.js
└── index.css
```

## Getting Started

### Prerequisites

- Node.js 14+ and npm/yarn

### Installation

```bash
npm install
```

### Running the App

```bash
npm start
```

The app will open at [http://localhost:3000](http://localhost:3000)

### Building for Production

```bash
npm run build
```

## Usage

1. **Upload Certificate**: Click the upload area or drag-and-drop to select a certificate image
2. **Verify**: Click "Verify Certificate" to start the verification process
3. **View Results**: Once processing is complete:
   - Left pane shows the original document images
   - Right pane shows official source images
   - Status panel displays the verification verdict (✅/❌)
4. **Verify Another**: Use the "Verify Another" button to reset and verify a different certificate

## API Integration

The application attempts to communicate with a backend API at `http://localhost:5000` by default. Set the `REACT_APP_API_URL` environment variable to change the API endpoint:

```bash
REACT_APP_API_URL=https://api.example.com npm start
```

### Expected API Response

```json
{
  "originalImages": [
    { "src": "data:image/png;base64,...", "alt": "Original document" }
  ],
  "officialImages": [
    { "src": "data:image/png;base64,...", "alt": "Official source" }
  ],
  "verdict": true
}
```

## Mock Data

When the backend is unavailable, the application automatically uses mock data showing:
- Sample original certificate pages
- Sample official source pages
- A passing verification verdict (✅)

This allows full functionality testing without a backend service.

## Accessibility

- Semantic HTML elements
- ARIA labels and roles
- Keyboard navigation support
- Focus management
- Screen reader friendly

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## License

MIT
