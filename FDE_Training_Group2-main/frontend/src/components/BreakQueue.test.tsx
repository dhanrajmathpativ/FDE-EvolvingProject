import { render, screen, within } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { vi } from 'vitest'
import type { Break } from '../api/client'
import { BreakQueue } from './BreakQueue'

const sample: Break[] = [
  {
    id: 'BRK-0001',
    trade_id: 'TRD-1',
    counterparty: 'Kestrel Capital',
    break_type: 'ssi_mismatch',
    status: 'open',
    opened_at: '2026-12-29T03:10:00Z',
    settlement_date: '2026-12-30T12:30:00Z',
    value_inr: 18450000,
    description: 'Custodian changed',
  },
  {
    id: 'BRK-0002',
    trade_id: 'TRD-2',
    counterparty: 'Aurora Asset Mgmt',
    break_type: 'allocation',
    status: 'pending_approval',
    opened_at: '2026-12-29T03:25:00Z',
    settlement_date: '2026-12-30T12:30:00Z',
    value_inr: 7200000,
    description: 'Split into 2 not 3',
  },
]

describe('BreakQueue', () => {
  it('lists breaks from the API', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValue(Response.json(sample))

    render(<BreakQueue />)

    const rows = await screen.findAllByRole('row')
    expect(rows).toHaveLength(3) // header + 2
    expect(within(rows[1]).getByText('SSI mismatch')).toBeInTheDocument()
    expect(within(rows[2]).getByText('pending approval')).toBeInTheDocument()
  })

  it('refetches with the selected break type', async () => {
    const fetchMock = vi.spyOn(globalThis, 'fetch').mockImplementation(async () => Response.json([]))
    render(<BreakQueue />)
    await screen.findByText('No breaks.')

    await userEvent.selectOptions(screen.getByLabelText('Break type'), 'allocation')

    expect(fetchMock).toHaveBeenLastCalledWith('/api/breaks?break_type=allocation', expect.anything())
  })

  it('shows an error when the API fails', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValue(new Response(null, { status: 500 }))

    render(<BreakQueue />)

    expect(await screen.findByRole('alert')).toHaveTextContent('GET /breaks failed: 500')
  })
})
