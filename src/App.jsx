
import { useState } from 'react'
import './App.css'

function App() {
  const [active, setActive] = useState('Dashboard')
  const [file, setFile] = useState(null)
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const menu = [
    ['🏠', 'Dashboard'],
    ['📄', 'PDF Chat'],
    ['🎓', 'Exam Preparation'],
    ['📚', 'Previous Papers'],
    ['📝', 'Study Notes'],
    ['✍️', 'Mock Tests'],
  ]

  const uploadPDF = async () => {
    if (!file) {
      setError('Please select a PDF first.')
      return
    }

    const formData = new FormData()
    formData.append('file', file)

    setLoading(true)
    setError('')
    setResult(null)

    try {
      const response = await fetch('http://127.0.0.1:8000/upload-pdf', {
        method: 'POST',
        body: formData,
      })

      const data = await response.json()
      if (!response.ok) throw new Error(data.detail || 'Upload failed')

      setResult(data)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  const features = [
    ['🎓', 'Exam Preparation', 'Prepare exam-oriented answers according to marks.'],
    ['📚', 'Previous Papers', 'Explore previous year question papers.'],
    ['📝', 'Study Notes', 'Create simple and useful revision notes.'],
    ['✍️', 'Mock Tests', 'Test your knowledge with practice questions.'],
  ]

  return (
    <div className="app-layout">
      <aside className="sidebar">
        <div className="brand">DocuMind <span>AI.</span></div>
        <p className="menu-heading">MAIN MENU</p>

        {menu.map(([icon, name]) => (
          <button
            key={name}
            className={`nav-item ${active === name ? 'active' : ''}`}
            onClick={() => setActive(name)}
          >
            <span>{icon}</span> {name}
          </button>
        ))}

        <div className="sidebar-bottom">
          <div className="student-avatar">S</div>
          <div>
            <strong>Student</strong>
            <small>Learning Workspace</small>
          </div>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div>
            <h1>{active}</h1>
            <p>Your personal AI-powered study space.</p>
          </div>
          <div className="top-profile">👋 Hello, Student</div>
        </header>

        <section className="welcome-banner">
          <div>
            <span className="welcome-tag">YOUR AI STUDY COMPANION</span>
            <h2>Learn Smarter.<br />Achieve More. ✨</h2>
            <p>Understand documents, prepare for exams and make learning easier with DocuMind AI.</p>
            <button onClick={() => setActive('PDF Chat')}>Explore PDF Chat →</button>
          </div>
          <div className="banner-art">📚</div>
        </section>

        <section className="section">
          <div className="section-heading">
            <div>
              <h2>What would you like to do?</h2>
              <p>Choose a tool to start learning.</p>
            </div>
          </div>

          <div className="feature-grid">
            {features.map(([icon, title, description]) => (
              <button className="feature-card" key={title} onClick={() => setActive(title)}>
                <span className="feature-icon">{icon}</span>
                <h3>{title}</h3>
                <p>{description}</p>
                <span className="card-link">Explore tool →</span>
              </button>
            ))}
          </div>
        </section>

        <section className="upload-section">
          <div>
            <span className="upload-icon">📄</span>
            <h2>Chat with your PDF</h2>
            <p>Upload your study material and let DocuMind AI extract its text.</p>
          </div>

          <div className="upload-box">
            <input
              type="file"
              accept=".pdf,application/pdf"
              onChange={(e) => {
                setFile(e.target.files[0])
                setError('')
                setResult(null)
              }}
            />
            <button onClick={uploadPDF} disabled={loading}>
              {loading ? 'Uploading...' : 'Upload PDF'}
            </button>
            {file && <p>Selected: {file.name}</p>}
            {error && <p className="error">{error}</p>}
          </div>
        </section>

        {result && (
          <section className="result-card">
            <h2>✅ PDF Uploaded Successfully!</h2>
            <p>File: {result.filename}</p>
            <p>Total pages: {result.total_pages}</p>
            <h3>Extracted Text</h3>
            <pre>{result.extracted_text || 'No readable text found in this PDF.'}</pre>
          </section>
        )}

        <footer>Made with 💜 for smarter learning | DocuMind AI</footer>
      </main>
    </div>
  )
}

export default App
