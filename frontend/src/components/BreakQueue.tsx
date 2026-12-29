import { useEffect, useState } from 'react'
import { BREAK_TYPES, getBreaks, type Break, type BreakType } from '../api/client'

type State =
  | { kind: 'loading' }
  | { kind: 'ok'; breaks: Break[] }
  | { kind: 'error'; message: string }

const inr = new Intl.NumberFormat('en-IN', {
  style: 'currency',
  currency: 'INR',
  maximumFractionDigits: 0,
})

export function BreakQueue() {
  const [breakType, setBreakType] = useState<BreakType | ''>('')
  const [state, setState] = useState<State>({ kind: 'loading' })

  useEffect(() => {
    const controller = new AbortController()
    getBreaks({ breakType: breakType || undefined }, { signal: controller.signal })
      .then((breaks) => setState({ kind: 'ok', breaks }))
      .catch((err: unknown) => {
        if (controller.signal.aborted) return
        setState({ kind: 'error', message: err instanceof Error ? err.message : String(err) })
      })
    return () => controller.abort()
  }, [breakType])

  return (
    <section aria-labelledby="queue-heading">
      <h2 id="queue-heading">Break queue</h2>
      <label>
        Break type{' '}
        <select
          value={breakType}
          onChange={(e) => {
            setState({ kind: 'loading' })
            setBreakType(e.target.value as BreakType | '')
          }}
        >
          <option value="">All types</option>
          {Object.entries(BREAK_TYPES).map(([value, label]) => (
            <option key={value} value={value}>
              {label}
            </option>
          ))}
        </select>
      </label>

      {state.kind === 'loading' && <p role="status">Loading breaks…</p>}
      {state.kind === 'error' && <p role="alert">Could not load breaks: {state.message}</p>}
      {state.kind === 'ok' && state.breaks.length === 0 && <p>No breaks.</p>}
      {state.kind === 'ok' && state.breaks.length > 0 && (
        <table>
          <thead>
            <tr>
              <th scope="col">Break</th>
              <th scope="col">Type</th>
              <th scope="col">Counterparty</th>
              <th scope="col">Value</th>
              <th scope="col">Status</th>
              <th scope="col">Description</th>
            </tr>
          </thead>
          <tbody>
            {state.breaks.map((b) => (
              <tr key={b.id}>
                <td>{b.id}</td>
                <td>{BREAK_TYPES[b.break_type]}</td>
                <td>{b.counterparty}</td>
                <td className="num">{inr.format(b.value_inr)}</td>
                <td>{b.status.replace('_', ' ')}</td>
                <td>{b.description}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </section>
  )
}
