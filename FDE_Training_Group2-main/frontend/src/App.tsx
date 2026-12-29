import { BreakQueue } from './components/BreakQueue'
import { HealthStatus } from './components/HealthStatus'

function App() {
  return (
    <main className="app">
      <header>
        <h1>Settlement Desk Copilot</h1>
        <p className="muted">Northbridge ops console · synthetic data only</p>
        <HealthStatus />
      </header>
      <BreakQueue />
    </main>
  )
}

export default App
