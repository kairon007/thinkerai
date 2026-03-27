import { createContext, useContext, useState, useEffect } from 'react'
import axios from 'axios'

const AuthContext = createContext(null)

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null)
  const [token, setToken] = useState(localStorage.getItem('token'))
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    if (token) {
      fetchUser()
    } else {
      setLoading(false)
    }
  }, [token])

  const fetchUser = async () => {
    try {
      const response = await axios.get(`${API_URL}/api/v1/auth/me`, {
        headers: { Authorization: `Bearer ${token}` }
      })
      setUser(response.data)
    } catch (error) {
      console.error('Failed to fetch user:', error)
      logout()
    } finally {
      setLoading(false)
    }
  }

  const login = async (email, password) => {
    const response = await axios.post(`${API_URL}/api/v1/auth/login`, {
      email,
      password
    })
    const newToken = response.data.access_token
    localStorage.setItem('token', newToken)
    setToken(newToken)
    setUser(response.data)
    return response.data
  }

  const register = async (email, password) => {
    const response = await axios.post(`${API_URL}/api/v1/auth/register`, {
      email,
      password
    })
    const newToken = response.data.access_token
    localStorage.setItem('token', newToken)
    setToken(newToken)
    return response.data
  }

  const logout = () => {
    localStorage.removeItem('token')
    setToken(null)
    setUser(null)
  }

  const getQuota = () => {
    if (!user) return null
    const remaining = user.subscription_tier === 'paid' ? -1 : Math.max(0, 3 - user.queries_used_this_month)
    return {
      used: user.queries_used_this_month,
      remaining,
      tier: user.subscription_tier,
      resetDate: user.billing_cycle_reset
    }
  }

  return (
    <AuthContext.Provider value={{ user, token, loading, login, register, logout, getQuota }}>
      {children}
    </AuthContext.Provider>
  )
}

export function useAuth() {
  const context = useContext(AuthContext)
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider')
  }
  return context
}