import { describe, it, expect } from 'vitest'
import { resolveApiBaseUrl } from '../services/api'

describe('resolveApiBaseUrl (Vercel / Local Deployment)', () => {
  it('defaults to /api/v1 when VITE_API_BASE_URL is unset', () => {
    expect(resolveApiBaseUrl('')).toBe('/api/v1')
    expect(resolveApiBaseUrl(undefined)).toBe('/api/v1')
  })

  it('appends /api/v1 to bare cloud backend origin and strips trailing slashes', () => {
    expect(resolveApiBaseUrl('https://pillsync-api.onrender.com/')).toBe(
      'https://pillsync-api.onrender.com/api/v1'
    )
    expect(resolveApiBaseUrl('https://pillsync-api.onrender.com/api/v1/')).toBe(
      'https://pillsync-api.onrender.com/api/v1'
    )
  })
})
