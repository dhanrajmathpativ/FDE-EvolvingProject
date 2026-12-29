import { render, screen } from '@testing-library/react'
import { vi } from 'vitest'
import App from './App'

describe('App', () => {
  it('renders the ops console', async () => {
    vi.spyOn(globalThis, 'fetch').mockImplementation(async (input) =>
      String(input).endsWith('/health')
        ? Response.json({ status: 'ok', version: '0.1.0' })
        : Response.json([]),
    )
    render(<App />)
    expect(screen.getByRole('heading', { name: 'Settlement Desk Copilot' })).toBeInTheDocument()
    expect(await screen.findByText('No breaks.')).toBeInTheDocument()
  })
})
