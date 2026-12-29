import axios from 'axios'

export function resolveApiBaseUrl(envBase = import.meta.env.VITE_API_BASE_URL) {
  const clean = (envBase || '').trim().replace(/\/+$/, '')
  if (!clean) return '/api/v1'
  return clean.endsWith('/api/v1') ? clean : `${clean}/api/v1`
}

const api = axios.create({
  baseURL: resolveApiBaseUrl(),
  headers: {
    'Content-Type': 'application/json',
  },
})

// Attach Bearer token and active family profile header to outgoing requests
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('pillsync_token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    const familyMemberId = localStorage.getItem('pillsync_family_member_id')
    if (familyMemberId) {
      config.headers['X-Family-Member-Id'] = familyMemberId
    }
    return config
  },
  (error) => Promise.reject(error)
)

// Handle 401 Unauthorized responses
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response && error.response.status === 401) {
      // Clear token if invalid/expired
      localStorage.removeItem('pillsync_token')
      localStorage.removeItem('pillsync_user')
    }
    return Promise.reject(error)
  }
)

export default api

