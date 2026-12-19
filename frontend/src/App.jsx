import { useState } from 'react'
import './App.css'

function App() {
  const [active, setActive] = useState('Dashboard')

  const menu = [
    { name: 'Dashboard', icon: '🏠' },
    { name: 'PDF Chat', icon: '📄' },
    { name: 'Exam Prep AI', icon: '🎓' },
    { name: 'Previous Papers', icon: '📚' },
    { name: 'Study Notes', icon: '📝' },
    { name: 'Mock Tests', icon: '✍️' },
  ]

  const features = [
    {
      icon: '📄',
      title: 'Chat with PDF',
      description: 'Upload your documents and ask questions to understand them quickly.',
      button: 'Upload PDF',
    },
    {
      icon: '🎓',
      title: 'Exam Preparation',
      description: 'Generate exam-oriented answers based on marks and important topics.',
      button: 'Start Preparing',
    },
    {
      icon: '📚',
      title: 'Previous Year Papers',
      description: 'Explore question papers and identify frequently repeated questions.',
      button: 'Explore Papers',
    },
    {
      icon: '📝',
      title: 'Smart Study Notes',
      description: 'Create concise revision notes from your study materials.',
      button: 'Create Notes',
    },
  ]

  return (
    <div className="app">
      <aside className="sidebar">
        <div className="logo">DocuMind<span> AI.</span></div>

        <p className="nav-title">MENU</p>

        {menu.map((item) => (
          <div
            key={item.name}
            className={`nav-item ${active === item.name ? 'active' : ''}`}
            onClick={() => setActive(item.name)}
          >
            {item.icon} &nbsp; {item.name}
          </div>
        ))}

        <p className="nav-title">YOUR ACCOUNT</p>
        <div className="nav-item">⚙️ &nbsp; Settings</div>
        <div className="nav-item">❓ &nbsp; Help Center</div>
      </aside>

      <main className="main">
        <header className="topbar">
          <div>
            <h1>{active}</h1>
            <p>Your personal AI-powered study workspace.</p>
          </div>
          <div className="profile">👤 Student</div>
        </header>

        <section className="hero-card">
          <h2>Learn Smarter with DocuMind AI ✨</h2>
          <p>
            Your intelligent study companion. Understand PDFs, prepare for
            exams, discover important questions and study with confidence.
          </p>
          <button className="action-btn" onClick={() => setActive('PDF Chat')}>
            Get Started →
          </button>
        </section>

        <h2 className="section-title">Your Learning Tools</h2>

        <section className="cards">
          {features.map((feature) => (
            <div className="feature-card" key={feature.title}>
              <div className="feature-icon">{feature.icon}</div>
              <h3>{feature.title}</h3>
              <p>{feature.description}</p>
              <button
                className="action-btn"
                onClick={() => setActive(feature.title)}
              >
                {feature.button} →
              </button>
            </div>
          ))}
        </section>

        <h2 className="section-title">Your Study Space</h2>

        <section className="hero-card">
          <h2>Ready for your next exam? 🚀</h2>
          <p>
            Organize your learning, revise important topics and make every
            study session count.
          </p>
        </section>
      </main>
    </div>
  )
}

export default App