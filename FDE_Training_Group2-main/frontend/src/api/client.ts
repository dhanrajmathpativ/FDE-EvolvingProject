const API_BASE = import.meta.env.VITE_API_BASE ?? '/api'

export class ApiError extends Error {
  readonly status: number

  constructor(status: number, message: string) {
    super(message)
    this.name = 'ApiError'
    this.status = status
  }
}

export async function apiGet<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    ...init,
    headers: { Accept: 'application/json', ...init?.headers },
  })
  if (!response.ok) {
    throw new ApiError(response.status, `GET ${path} failed: ${response.status}`)
  }
  return (await response.json()) as T
}

// --- Types mirror backend/src/sdc/domain/models.py --------------------------------------------

export interface HealthResponse {
  status: string
  version: string
}

export const BREAK_TYPES = {
  ssi_mismatch: 'SSI mismatch',
  allocation: 'Missing or wrong allocation',
  price_quantity: 'Price or quantity mismatch',
  unmatched_confirmation: 'Unmatched confirmation',
  insufficient_securities: 'Insufficient securities',
  corporate_action: 'Corporate-action impact',
} as const

export type BreakType = keyof typeof BREAK_TYPES
export type BreakStatus = 'open' | 'pending_approval' | 'resolved'

export interface Break {
  id: string
  trade_id: string
  counterparty: string
  break_type: BreakType
  status: BreakStatus
  opened_at: string
  settlement_date: string
  value_inr: number
  description: string
}

// --- Endpoints --------------------------------------------------------------------------------

export const getHealth = (init?: RequestInit) => apiGet<HealthResponse>('/health', init)

export function getBreaks(filter: { breakType?: BreakType } = {}, init?: RequestInit) {
  const params = new URLSearchParams()
  if (filter.breakType) params.set('break_type', filter.breakType)
  const query = params.size ? `?${params}` : ''
  return apiGet<Break[]>(`/breaks${query}`, init)
}
