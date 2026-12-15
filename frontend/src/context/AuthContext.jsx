import React, { createContext, useContext, useState, useEffect } from 'react'
import api from '../services/api'

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    // Check if an active session already exists in localStorage
    const savedToken = localStorage.getItem('pillsync_token')
    const savedUser = localStorage.getItem('pillsync_user')

    if (savedToken && savedUser) {
      try {
        setUser(JSON.parse(savedUser))
        setLoading(false)
        return
      } catch (e) {
        localStorage.removeItem('pillsync_token')
        localStorage.removeItem('pillsync_user')
      }
    }

    // No active session: keep user null so the Sign In / Register screen is the first page
    setUser(null)
    setLoading(false)
  }, [])

  const login = async (email, password) => {
    const response = await api.post('/auth/login', { email, password })
    const { access_token, role, user_id, full_name } = response.data

    const userData = {
      id: user_id,
      email: response.data.email,
      role,
      full_name,
    }

    localStorage.setItem('pillsync_token', access_token)
    localStorage.setItem('pillsync_user', JSON.stringify(userData))
    setUser(userData)
    return userData
  }

  const register = async (registerData) => {
    const response = await api.post('/auth/register', registerData)
    const { access_token, role, user_id, full_name } = response.data

    const userData = {
      id: user_id,
      email: response.data.email,
      role,
      full_name,
    }

    localStorage.setItem('pillsync_token', access_token)
    localStorage.setItem('pillsync_user', JSON.stringify(userData))

    // Always store registered patient's email and password for seamless 1-click login and demo persistence
    if ((registerData.role || role)?.toUpperCase() === 'PATIENT') {
      localStorage.setItem('pillsync_registered_patient', JSON.stringify({
        email: registerData.email,
        password: registerData.password,
        full_name: registerData.full_name || full_name,
        role: 'PATIENT',
      }))
    }

    setUser(userData)
    return userData
  }

  const logout = () => {
    localStorage.removeItem('pillsync_token')
    localStorage.removeItem('pillsync_user')
    setUser(null)
  }

  return (
    <AuthContext.Provider
      value={{
        user,
        isAuthenticated: !!user,
        loading,
        login,
        register,
        logout,
      }}
    >
      {!loading && children}
    </AuthContext.Provider>
  )
}

export function useAuth() {
  const context = useContext(AuthContext)
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider')
  }
  return context
}

