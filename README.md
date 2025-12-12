# Full Stack Application

A modern full-stack web application built with React, FastAPI, and MongoDB, containerized with Docker Compose.

## Technology Stack

### Frontend
- **React 18** - Modern React with hooks and functional components
- **Vite** - Fast build tool and development server
- **React Router** - Client-side routing
- **Zustand** - Lightweight state management
- **CSS** - Custom styling with responsive design

### Backend
- **FastAPI** - Modern, fast web framework for Python
- **Uvicorn** - ASGI server for Python
- **Motor** - Async MongoDB driver for Python
- **Pydantic** - Data validation and serialization

### Database
- **MongoDB** - NoSQL document database

### Development
- **Docker Compose** - Multi-container orchestration
- **Hot reloading** - Development-time auto-reload for both frontend and backend

## Quick Start

### Prerequisites
- Docker and Docker Compose
- Node.js 18+ (for local development without Docker)
- Python 3.11+ (for local development without Docker)

### Running with Docker Compose (Recommended)

1. **Clone and navigate to the project:**
   ```bash
   git clone <repository-url>
   cd full-stack-app
   ```

2. **Start all services:**
   ```bash
   docker compose up --build
   ```

3. **Access the application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

### Services

The application consists of three main services:

1. **Frontend** (React + Vite)
   - Port: 3000
   - Hot reloading enabled
   - Vite proxy configured for API requests

2. **Backend** (FastAPI)
   - Port: 8000
   - Auto-reload enabled
   - Health check endpoint: `/api/health`
   - API documentation at `/docs`

3. **Database** (MongoDB)
   - Port: 27017
   - Pre-configured with initial data
   - Automatic indexing

## Local Development (Without Docker)

### Frontend Development

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start development server:**
   ```bash
   npm run dev
   ```

4. **Access at:** http://localhost:3000

### Backend Development

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start development server:**
   ```bash
   python main.py
   ```

5. **Access at:** http://localhost:8000

### Database Setup

For local development, ensure MongoDB is running locally:

1. **Install MongoDB** (if not using Docker)
2. **Start MongoDB service:**
   ```bash
   # macOS (with Homebrew)
   brew services start mongodb/brew/mongodb-community
   
   # Linux
   sudo systemctl start mongod
   
   # Docker
   docker run -d -p 27017:27017 --name mongodb mongo:7
   ```

## API Endpoints

### Health Check
- **GET** `/api/health` - Application health status
- **GET** `/api/` - Root endpoint with API information

### Frontend Pages
- **/** - Home page with system status
- **/about** - About page with technology stack information

## Environment Configuration

### Backend Environment Variables

Copy `backend/.env.example` to `backend/.env` and customize:

```bash
# MongoDB Configuration
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=fullstack_app

# API Configuration
API_TITLE="Full Stack API"
API_DESCRIPTION="A full stack application with FastAPI backend"
API_VERSION="1.0.0"

# CORS Configuration
CORS_ORIGINS=["http://localhost:3000"]
```

### Frontend Environment Variables

For production builds, create `frontend/.env`:

```bash
VITE_API_URL=http://localhost:8000
```

## Project Structure

```
/
├── frontend/                 # React + Vite frontend
│   ├── src/
│   │   ├── pages/           # React components
│   │   ├── App.jsx          # Main app component
│   │   ├── main.jsx         # App entry point
│   │   └── index.css        # Global styles
│   ├── package.json         # Frontend dependencies
│   ├── vite.config.js       # Vite configuration
│   ├── index.html           # HTML template
│   └── Dockerfile           # Frontend container
├── backend/                  # FastAPI backend
│   ├── app/
│   │   ├── main.py          # FastAPI app factory
│   │   ├── config.py        # Application settings
│   │   ├── database.py      # MongoDB connection
│   │   └── routers/         # API route handlers
│   ├── requirements.txt     # Python dependencies
│   ├── main.py              # Uvicorn server entry
│   ├── .env.example         # Environment template
│   └── Dockerfile           # Backend container
├── docker-compose.yml        # Multi-container orchestration
├── init-mongo.js            # Database initialization
└── README.md                # This file
```

## Development Features

### Hot Reloading
- **Frontend**: Vite provides instant HMR for React components
- **Backend**: Uvicorn auto-reloads on Python file changes

### API Proxy
The frontend is configured with a Vite proxy that forwards `/api` requests to the backend, eliminating CORS issues during development.

### Health Monitoring
The frontend includes a health check button that verifies backend connectivity and displays the connection status.

### Database Integration
MongoDB is pre-configured with:
- Initial database setup
- Sample user data
- Proper indexing for performance

## Troubleshooting

### Common Issues

1. **Port conflicts:**
   - Ensure ports 3000, 8000, and 27017 are available
   - Modify `docker-compose.yml` to change ports if needed

2. **Docker issues:**
   - Rebuild containers: `docker compose down && docker compose up --build`
   - Check logs: `docker compose logs [service-name]`

3. **Backend connection issues:**
   - Verify MongoDB is running: `docker compose logs mongodb`
   - Check backend logs: `docker compose logs backend`

4. **Frontend not loading:**
   - Check if build completed successfully
   - Verify port 3000 is not in use

### Logs
View logs for all services:
```bash
docker compose logs -f
```

View logs for specific service:
```bash
docker compose logs -f frontend
docker compose logs -f backend
docker compose logs -f mongodb
```

## Next Steps

This scaffold provides a solid foundation for building a full-stack application. Consider adding:

- User authentication and authorization
- More comprehensive API endpoints
- Database migrations and models
- Testing suite (Jest for frontend, pytest for backend)
- CI/CD pipeline
- Production build configurations
- Monitoring and logging solutions

## License

This project is a scaffold/template for educational and development purposes.
