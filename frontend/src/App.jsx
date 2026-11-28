import { useEffect, useState } from 'react'

const API_URL = import.meta.env.VITE_API_URL

function App() {
  const [calls, setCalls] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    async function loadCalls() {
      try {
        const res = await fetch(`${API_URL}/calls`)
        if (!res.ok) throw new Error(`API returned ${res.status}`)
        setCalls(await res.json())
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }
    loadCalls()
  }, [])

  return (
    <main>
      <h1>Call Log</h1>
      {loading && <p>Loading calls…</p>}
      {error && <p>Could not load calls: {error}</p>}
      <ul>
        {calls.map((call) => (
          <li key={call.id}>
            <b>{call.caller}</b>: {call.summary}{' '}
            <small>({new Date(call.created_at).toLocaleString()})</small>
          </li>
        ))}
      </ul>
    </main>
  )
}

export default App