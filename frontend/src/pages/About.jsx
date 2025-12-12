import React from 'react'

function About() {
  return (
    <div className="about">
      <h1>About This Application</h1>
      <p>
        This is a full-stack web application built with modern technologies:
      </p>
      <div className="tech-stack">
        <h2>Technology Stack</h2>
        <div className="tech-grid">
          <div className="tech-item">
            <h3>Frontend</h3>
            <ul>
              <li>React 18</li>
              <li>Vite (Build tool)</li>
              <li>React Router</li>
              <li>Zustand (State management)</li>
            </ul>
          </div>
          <div className="tech-item">
            <h3>Backend</h3>
            <ul>
              <li>FastAPI</li>
              <li>Python</li>
              <li>MongoDB with Motor</li>
              <li>Uvicorn</li>
            </ul>
          </div>
          <div className="tech-item">
            <h3>Development</h3>
            <ul>
              <li>Docker Compose</li>
              <li>Hot reloading</li>
              <li>API proxy configuration</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  )
}

export default About
