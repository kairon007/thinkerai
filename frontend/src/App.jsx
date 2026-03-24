import { useState } from 'react'
import axios from 'axios'
import './App.css'

function App() {
  const [content, setContent] = useState('')
  const [persona, setPersona] = useState('general_user')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  const analyze = async () => {
    if (!content.trim()) return

    setLoading(true)
    setError(null)
    setResult(null)

    try {
      const response = await axios.post('http://localhost:8000/api/v1/analyze', {
        content,
        persona
      })
      setResult(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="container">
      <header>
        <h1>AI Content Intelligence</h1>
        <p>Analyze content through multi-agent pipeline</p>
      </header>

      <main>
        <div className="input-section">
          <label>Content to analyze</label>
          <textarea
            value={content}
            onChange={(e) => setContent(e.target.value)}
            placeholder="Enter text, tweet, or content to analyze..."
            rows={5}
          />

          <div className="controls">
            <label>Persona:</label>
            <select value={persona} onChange={(e) => setPersona(e.target.value)}>
              <option value="general_user">General User</option>
              <option value="creator">Creator</option>
              <option value="founder">Founder</option>
            </select>

            <button onClick={analyze} disabled={loading || !content.trim()}>
              {loading ? 'Analyzing...' : 'Analyze'}
            </button>
          </div>
        </div>

        {error && <div className="error">{error}</div>}

        {result && (
          <div className="results">
            <section>
              <h2>Claims</h2>
              {result.claims.length === 0 ? (
                <p className="empty">No claims extracted</p>
              ) : (
                <ul>
                  {result.claims.map((claim, i) => (
                    <li key={i}>
                      <strong>{claim.claim_text}</strong>
                      <span className="badge">{claim.claim_type}</span>
                      <span className="confidence">{claim.confidence}</span>
                    </li>
                  ))}
                </ul>
              )}
            </section>

            <section>
              <h2>Stakeholders</h2>
              {result.stakeholders.length === 0 ? (
                <p className="empty">No stakeholders identified</p>
              ) : (
                <ul>
                  {result.stakeholders.map((s, i) => (
                    <li key={i}>
                      <strong>{s.name}</strong>
                      <span className="badge">{s.type}</span>
                      <span className={`relationship ${s.relationship}`}>{s.relationship}</span>
                      <p>{s.reasoning}</p>
                    </li>
                  ))}
                </ul>
              )}
            </section>

            <section>
              <h2>Narrative</h2>
              <div className="narrative-cards">
                <div className="card">
                  <span className="label">Type</span>
                  <span className="value">{result.narrative.narrative_type}</span>
                </div>
                <div className="card">
                  <span className="label">Tone</span>
                  <span className="value">{result.narrative.emotional_tone}</span>
                </div>
                <div className="card">
                  <span className="label">Persuasion</span>
                  <span className="value">{result.narrative.persuasion_level}</span>
                </div>
              </div>
            </section>

            <section>
              <h2>Impact</h2>
              <div className="impact-section">
                <h3>Short-term (0-7 days)</h3>
                {result.impact.short_term_effects.length === 0 ? (
                  <p className="empty">No effects predicted</p>
                ) : (
                  <ul>
                    {result.impact.short_term_effects.map((e, i) => (
                      <li key={i} className={e.likelihood}>
                        {e.description}
                        <span className="stakeholders">{e.affected_stakeholders.join(', ')}</span>
                      </li>
                    ))}
                  </ul>
                )}
              </div>
              <div className="impact-section">
                <h3>Medium-term (1-4 weeks)</h3>
                {result.impact.medium_term_effects.length === 0 ? (
                  <p className="empty">No effects predicted</p>
                ) : (
                  <ul>
                    {result.impact.medium_term_effects.map((e, i) => (
                      <li key={i} className={e.likelihood}>
                        {e.description}
                        <span className="stakeholders">{e.affected_stakeholders.join(', ')}</span>
                      </li>
                    ))}
                  </ul>
                )}
              </div>
              <div className="impact-section">
                <h3>Long-term (1-6 months)</h3>
                {result.impact.long_term_effects.length === 0 ? (
                  <p className="empty">No effects predicted</p>
                ) : (
                  <ul>
                    {result.impact.long_term_effects.map((e, i) => (
                      <li key={i} className={e.likelihood}>
                        {e.description}
                        <span className="stakeholders">{e.affected_stakeholders.join(', ')}</span>
                      </li>
                    ))}
                  </ul>
                )}
              </div>
            </section>

            <section>
              <h2>Strategy Recommendations</h2>
              {result.strategy.length === 0 ? (
                <p className="empty">No recommendations</p>
              ) : (
                <ul>
                  {result.strategy.map((action, i) => (
                    <li key={i}>
                      <strong>{action.title}</strong>
                      <span className="badge">{action.intent}</span>
                      <p>{action.description}</p>
                    </li>
                  ))}
                </ul>
              )}
            </section>
          </div>
        )}
      </main>
    </div>
  )
}

export default App
