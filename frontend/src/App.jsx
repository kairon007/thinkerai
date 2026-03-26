import { useState } from 'react'
import axios from 'axios'
import { AuthProvider, useAuth } from './context/AuthContext'
import AuthModal from './components/AuthModal'
import './App.css'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

function AppContent() {
  const [content, setContent] = useState('')
  const [persona, setPersona] = useState('general_user')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)
  const [expandedItem, setExpandedItem] = useState(null)
  const [authModalOpen, setAuthModalOpen] = useState(false)
  const [authMode, setAuthMode] = useState('login')

  const { user, token, login, register, logout, getQuota, loading: authLoading } = useAuth()

  const analyze = async () => {
    if (!content.trim()) return
    if (!token) {
      setAuthModalOpen(true)
      setAuthMode('login')
      return
    }

    setLoading(true)
    setError(null)
    setResult(null)

    try {
      const response = await axios.post(`${API_URL}/api/v1/analyze`, {
        content,
        persona
      }, {
        headers: { Authorization: `Bearer ${token}` }
      })
      setResult(response.data)
    } catch (err) {
      const detail = err.response?.data?.detail
      if (err.response?.status === 429) {
        setError(detail?.message || 'Quota exceeded. Upgrade to paid for unlimited queries.')
      } else {
        setError(detail || err.message)
      }
    } finally {
      setLoading(false)
    }
  }

  const openLogin = () => {
    setAuthMode('login')
    setAuthModalOpen(true)
  }

  const openRegister = () => {
    setAuthMode('register')
    setAuthModalOpen(true)
  }

  const quota = getQuota()

  return (
    <div className="obsidian-container">
      {/* Auth Modal */}
      <AuthModal
        isOpen={authModalOpen}
        onClose={() => setAuthModalOpen(false)}
        initialMode={authMode}
      />

      {/* Sidebar */}
      <aside className="sidebar">
        <div className="logo-section">
          <div className="logo-icon">
            <span className="material-symbols-outlined">deployed_code</span>
          </div>
          <div className="logo-text">
            <h1>Obsidian AI</h1>
            <p>Intelligence Engine</p>
          </div>
        </div>
        <nav className="nav-menu">
          <a href="#" className="nav-item active">
            <span className="material-symbols-outlined">psychology</span>
            <span>Analyze</span>
          </a>
          <a href="#" className="nav-item">
            <span className="material-symbols-outlined">analytics</span>
            <span>Intelligence</span>
          </a>
          <a href="#" className="nav-item">
            <span className="material-symbols-outlined">auto_awesome</span>
            <span>Strategy</span>
          </a>
          <a href="#" className="nav-item">
            <span className="material-symbols-outlined">history</span>
            <span>History</span>
          </a>
        </nav>
        <div className="sidebar-footer">
          <a href="#" className="nav-item">
            <span className="material-symbols-outlined">settings</span>
            <span>Settings</span>
          </a>
          {user ? (
            <div className="user-profile">
              <div className="user-profile-top">
                <div className="avatar">
                  <span className="material-symbols-outlined">person</span>
                </div>
                <div className="user-info">
                  <p className="user-name">{user.email.split('@')[0]}</p>
                  <p className="user-tier">{user.subscription_tier === 'paid' ? 'Premium Tier' : 'Free Tier'}</p>
                </div>
                <button className="logout-btn" onClick={logout}>
                  <span className="material-symbols-outlined">logout</span>
                </button>
              </div>
              {quota && (
                <div className="quota-info">
                  <span className="quota-used">{quota.used}/3 used</span>
                  {quota.tier === 'free' && (
                    <button className="upgrade-btn" onClick={() => {}}>Upgrade</button>
                  )}
                </div>
              )}
            </div>
          ) : (
            <div className="auth-prompt">
              <button className="login-btn" onClick={openLogin}>Sign In</button>
              <button className="register-btn" onClick={openRegister}>Get Started</button>
            </div>
          )}
        </div>
      </aside>

      {/* Main Content */}
      <main className="main-content">
        {/* Top Header */}
        <header className="top-header">
          <div className="header-title">
            <h2>Obsidian Intelligence</h2>
            <nav className="header-nav">
              <a href="#" className="active">Dashboard</a>
              <a href="#">Reports</a>
              <a href="#">Archive</a>
            </nav>
          </div>
          <div className="header-actions">
            <div className="search-box">
              <span className="material-symbols-outlined">search</span>
              <input type="text" placeholder="Search archive..." />
            </div>
            <button className="icon-btn">
              <span className="material-symbols-outlined">notifications</span>
            </button>
            <button className="icon-btn">
              <span className="material-symbols-outlined">help_outline</span>
            </button>
            <button className="analyze-btn" onClick={analyze} disabled={loading || !content.trim()}>
              <span>{loading ? 'Analyzing...' : 'Analyze New'}</span>
              <span className="material-symbols-outlined">add</span>
            </button>
          </div>
        </header>

        {/* Content Area */}
        <div className="content-area">
          {/* Input & Stats Row */}
          <div className="input-stats-row">
          {/* Input Section */}
          <section className="input-section">
            <div className="section-header">
              <h3>
                <span className="accent-bar"></span>
                Narrative Input
              </h3>
              <span className="version-badge">Engine v4.2</span>
            </div>

            <div className="input-container">
              <textarea
                className="content-textarea"
                value={content}
                onChange={(e) => setContent(e.target.value)}
                placeholder="Paste the content to be analyzed here. The engine will extract claims, stakeholders, narratives, and incentives..."
                rows={5}
              />

              <div className="input-controls">
                <div className="persona-selector">
                  <span className="material-symbols-outlined">person_search</span>
                  <select value={persona} onChange={(e) => setPersona(e.target.value)}>
                    <option value="general_user">General User</option>
                    <option value="creator">Creator</option>
                    <option value="founder">Founder</option>
                  </select>
                </div>
                <div className="file-support">
                  <span className="material-symbols-outlined">attach_file</span>
                  <span>PDF/DOC Support</span>
                </div>
                <button
                  className="analyze-submit-btn"
                  onClick={analyze}
                  disabled={loading || !content.trim()}
                >
                  <span>{loading ? 'Processing...' : 'Initiate Analysis'}</span>
                  <span className="material-symbols-outlined">bolt</span>
                </button>
              </div>
            </div>
          </section>

          {/* Quick Stats */}
          <section className="quick-stats">
            <div className="stat-card">
              <p className="stat-label">Confidence</p>
              <h4 className="stat-value">{result ? '94.8' : '--'}<span>%</span></h4>
              <div className="stat-bar">
                <div className="stat-fill" style={{ width: result ? '94.8%' : '0%' }}></div>
              </div>
            </div>
            <div className="stat-card">
              <p className="stat-label">Complexity</p>
              <h4 className="stat-value">{result ? 'High' : '--'}</h4>
              <div className="complexity-dots">
                <span className={`dot ${result ? 'active' : ''}`}></span>
                <span className={`dot ${result ? 'active' : ''}`}></span>
                <span className={`dot ${result ? 'active' : ''}`}></span>
              </div>
            </div>
            <div className="stat-card">
              <p className="stat-label">Historical Relevance</p>
              <div className="chart-bars">
                <div className="bar" style={{ height: '30%' }}></div>
                <div className="bar" style={{ height: '60%' }}></div>
                <div className="bar" style={{ height: '45%' }}></div>
                <div className="bar" style={{ height: '80%' }}></div>
                <div className="bar" style={{ height: '25%' }}></div>
                <div className="bar" style={{ height: '100%' }}></div>
              </div>
              <p className="chart-note">{result ? 'Aligned with 12 existing archives' : 'Ready to analyze'}</p>
            </div>
          </section>
          </div>

          {/* Error Display */}
          {error && (
            <div className="error-toast">
              <span className="material-symbols-outlined">error</span>
              <div>
                <h4>Analysis Interrupted</h4>
                <p>{error}</p>
              </div>
              <button onClick={() => setError(null)}>
                <span className="material-symbols-outlined">close</span>
              </button>
            </div>
          )}

          {/* Results Section */}
          {(result || loading) && (
            <section className="results-grid">
              {/* Claims */}
              <div className={`result-card ${loading ? 'animating' : ''}`} style={loading ? { '--delay': '0s' } : {}}>
                <div className="card-header">
                  <div className="card-icon">
                    <span className="material-symbols-outlined">fact_check</span>
                  </div>
                  <h3>Claims Extraction</h3>
                  <span className="card-id">#CL-01</span>
                </div>
                <div className="card-content">
                  {result?.claims?.length === 0 ? (
                    <p className="empty">No claims extracted</p>
                  ) : (
                    result?.claims?.map((claim, i) => (
                      <div
                        key={i}
                        className={`claim-item ${claim.claim_type} ${expandedItem === `claim-${i}` ? 'expanded' : ''}`}
                        onClick={() => setExpandedItem(expandedItem === `claim-${i}` ? null : `claim-${i}`)}
                      >
                        <div className="claim-header">
                          <span className="claim-type">{claim.claim_type}</span>
                          <span className="claim-conf">CONF: {Math.round((claim.confidence === 'high' ? 1 : claim.confidence === 'medium' ? 0.6 : 0.3) * 100)}%</span>
                        </div>
                        <p>{claim.claim_text}</p>
                      </div>
                    ))
                  )}
                </div>
              </div>

              {/* Stakeholders */}
              <div className={`result-card ${loading ? 'animating' : ''}`} style={loading ? { '--delay': '0.5s' } : {}}>
                <div className="card-header">
                  <div className="card-icon secondary">
                    <span className="material-symbols-outlined">groups</span>
                  </div>
                  <h3>Stakeholder Matrix</h3>
                </div>
                <div className="card-content">
                  {result?.stakeholders?.length === 0 ? (
                    <p className="empty">No stakeholders identified</p>
                  ) : (
                    result?.stakeholders?.map((s, i) => (
                      <div
                        key={i}
                        className={`stakeholder-item ${expandedItem === `stakeholder-${i}` ? 'expanded' : ''}`}
                        onClick={() => setExpandedItem(expandedItem === `stakeholder-${i}` ? null : `stakeholder-${i}`)}
                      >
                        <div className="stakeholder-info">
                          <span className={`stakeholder-dot ${s.relationship}`}></span>
                          <span className="stakeholder-name">{s.name}</span>
                        </div>
                        <div className="stakeholder-right">
                          <span className={`stakeholder-type ${s.relationship}`}>{s.type}</span>
                          {expandedItem === `stakeholder-${i}` && s.reasoning && (
                            <p className="stakeholder-reasoning">{s.reasoning}</p>
                          )}
                          <span className="expand-icon">{expandedItem === `stakeholder-${i}` ? '−' : '+'}</span>
                        </div>
                      </div>
                    ))
                  )}
                </div>
              </div>

              {/* Narrative */}
              <div className={`result-card ${loading ? 'animating' : ''}`} style={loading ? { '--delay': '1s' } : {}}>
                <div className="card-header">
                  <div className="card-icon tertiary">
                    <span className="material-symbols-outlined">auto_stories</span>
                  </div>
                  <h3>Narrative DNA</h3>
                </div>
                <div className="card-content">
                  <div className="narrative-metric">
                    <div className="metric-header">
                      <span>Primary Tone</span>
                      <span className="metric-value">{result?.narrative?.emotional_tone || result?.narrative?.narrative}</span>
                    </div>
                    <div className="metric-bar">
                      <div className="metric-fill" style={{ width: '80%' }}></div>
                    </div>
                  </div>
                  <div className="narrative-metric">
                    <div className="metric-header">
                      <span>Persuasion Level</span>
                      <span className="metric-value">{result?.narrative?.persuasion_level}</span>
                    </div>
                    <div className="metric-dots">
                      <span className="dot active"></span>
                      <span className="dot active"></span>
                      <span className="dot active"></span>
                      <span className="dot active"></span>
                      <span className="dot"></span>
                    </div>
                  </div>
                  <div className="narrative-insight">
                    <p>Analysis based on extracted claims and linguistic patterns.</p>
                  </div>
                </div>
              </div>

              {/* Incentives */}
              <div className={`result-card ${loading ? 'animating' : ''}`} style={loading ? { '--delay': '1.5s' } : {}}>
                <div className="card-header">
                  <div className="card-icon">
                    <span className="material-symbols-outlined">monetization_on</span>
                  </div>
                  <h3>Underlying Incentives</h3>
                </div>
                <div className="card-content">
                  {result?.incentives && result?.incentives?.length > 0 ? (
                    result?.incentives?.map((inc, i) => (
                      <div
                        key={i}
                        className={`incentive-item ${expandedItem === `incentive-${i}` ? 'expanded' : ''}`}
                        onClick={() => setExpandedItem(expandedItem === `incentive-${i}` ? null : `incentive-${i}`)}
                      >
                        <span className="incentive-num">0{i + 1}.</span>
                        <div>
                          <p className="incentive-title">
                            {inc.stakeholder && <span className="stakeholder-name">[{inc.stakeholder}] </span>}
                            {inc.incentive_type}
                          </p>
                          {expandedItem === `incentive-${i}` && (
                            <p className="incentive-desc">{inc.incentive_description || inc.reasoning || 'Inferred motivation from narrative context.'}</p>
                          )}
                        </div>
                        <span className="expand-icon">{expandedItem === `incentive-${i}` ? '−' : '+'}</span>
                      </div>
                    ))
                  ) : (
                    <p className="empty">No incentives mapped</p>
                  )}
                </div>
              </div>

              {/* Impact */}
              <div className={`result-card ${loading ? 'animating' : ''}`} style={loading ? { '--delay': '2s' } : {}}>
                <div className="card-header">
                  <div className="card-icon neutral">
                    <span className="material-symbols-outlined">speed</span>
                  </div>
                  <h3>Temporal Impact</h3>
                </div>
                <div className="card-content">
                  <div className="impact-item">
                    <div className="impact-badge short">
                      <span>Short</span>
                      <span className="material-symbols-outlined">bolt</span>
                    </div>
                    <div className="impact-effects">
                      {result?.impact?.short_term_effects?.length > 0 ? (
                        result?.impact?.short_term_effects?.map((e, i) => (
                          <p key={i}>{e.description}</p>
                        ))
                      ) : (
                        <p className="empty">No effects predicted</p>
                      )}
                    </div>
                  </div>
                  <div className="impact-item">
                    <div className="impact-badge mid">
                      <span>Mid</span>
                      <span className="material-symbols-outlined">calendar_month</span>
                    </div>
                    <div className="impact-effects">
                      {result?.impact?.medium_term_effects?.length > 0 ? (
                        result?.impact?.medium_term_effects?.map((e, i) => (
                          <p key={i}>{e.description}</p>
                        ))
                      ) : (
                        <p className="empty">No effects predicted</p>
                      )}
                    </div>
                  </div>
                  <div className="impact-item">
                    <div className="impact-badge long">
                      <span>Long</span>
                      <span className="material-symbols-outlined">all_inclusive</span>
                    </div>
                    <div className="impact-effects">
                      {result?.impact?.long_term_effects?.length > 0 ? (
                        result?.impact?.long_term_effects?.map((e, i) => (
                          <p key={i}>{e.description}</p>
                        ))
                      ) : (
                        <p className="empty">No effects predicted</p>
                      )}
                    </div>
                  </div>
                </div>
              </div>

              {/* Strategy */}
              <div className={`result-card strategy-card ${loading ? 'animating' : ''}`} style={loading ? { '--delay': '2.5s' } : {}}>
                <div className="card-header">
                  <div className="card-icon primary">
                    <span className="material-symbols-outlined">strategy</span>
                  </div>
                  <h3>Tactical Recommendations</h3>
                </div>
                <div className="card-content">
                  {result?.strategy?.length === 0 ? (
                    <p className="empty">No recommendations</p>
                  ) : (
                    result?.strategy?.map((action, i) => (
                      <button
                        key={i}
                        className={`strategy-btn ${expandedItem === `strategy-${i}` ? 'expanded' : ''}`}
                        onClick={() => setExpandedItem(expandedItem === `strategy-${i}` ? null : `strategy-${i}`)}
                      >
                        <div>
                          <p className="strategy-intent">{action.intent}</p>
                          <p className="strategy-title">{action.title}</p>
                          {expandedItem === `strategy-${i}` && (
                            <p className="strategy-desc">{action.description}</p>
                          )}
                        </div>
                        <span className="material-symbols-outlined">
                          {expandedItem === `strategy-${i}` ? 'expand_less' : 'arrow_forward_ios'}
                        </span>
                      </button>
                    ))
                  )}
                  <button className="generate-report-btn">
                    Generate Deep-Dive Report
                  </button>
                </div>
              </div>
            </section>
          )}
        </div>

        {/* Footer */}
        <footer className="footer">
          <div className="footer-status">
            <span className="status-indicator"></span>
            <span>SYSTEM OPERATIONAL</span>
            <span>LATENCY: 42MS</span>
            <span>QUEUE: EMPTY</span>
          </div>
          <div>
            <span>© 2024 OBSIDIAN INTELLIGENCE ENGINE</span>
          </div>
        </footer>
      </main>

      {/* Material Symbols */}
      <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=swap" rel="stylesheet" />
    </div>
  )
}

function App() {
  return (
    <AuthProvider>
      <AppContent />
    </AuthProvider>
  )
}

export default App
