import React from 'react'

function Home() {
  return (
    <div className="home">
      <h1>Welcome to the Full Stack App</h1>
      <p>This is the home page of our React + FastAPI application.</p>
      <div className="features">
        <h2>Features</h2>
        <ul>
          <li>React frontend with Vite</li>
          <li>FastAPI backend</li>
          <li>MongoDB database</li>
          <li>Docker Compose for orchestration</li>
        </ul>
      </div>
      <div className="status">
        <h2>System Status</h2>
        <button onClick={checkBackendHealth} className="btn-primary">
          Check Backend Health
        </button>
        <div id="health-status"></div>
      </div>
    </div>
  )
}

async function checkBackendHealth() {
  try {
    const response = await fetch('/api/health')
    const data = await response.json()
    const statusElement = document.getElementById('health-status')
    statusElement.innerHTML = `<p style="color: green;">✅ Backend is healthy: ${data.status}</p>`
  } catch (error) {
    const statusElement = document.getElementById('health-status')
    statusElement.innerHTML = '<p style="color: red;">❌ Backend is not responding</p>'
  }
}

export default Home
