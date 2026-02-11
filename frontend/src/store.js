import { create } from 'zustand'
import api from './services/api'

export const useStore = create((set) => ({
  isAuthenticated: false,
  user: null,
  meetings: [],
  loading: false,
  error: null,

  checkAuth: async () => {
    try {
      const response = await api.get('/auth/status')
      set({ isAuthenticated: response.data.authenticated })
    } catch (error) {
      set({ isAuthenticated: false })
    }
  },

  login: async (authUrl) => {
    window.location.href = authUrl
  },

  logout: async () => {
    try {
      await api.post('/auth/logout')
      set({ isAuthenticated: false, user: null, meetings: [] })
    } catch (error) {
      set({ error: error.message })
    }
  },

  fetchMeetings: async (limit = 10) => {
    set({ loading: true, error: null })
    try {
      const response = await api.get('/meetings', { params: { limit } })
      set({ meetings: response.data.events, loading: false })
    } catch (error) {
      set({ error: error.message, loading: false })
    }
  },

  createMeeting: async (meetingData) => {
    set({ loading: true, error: null })
    try {
      const response = await api.post('/meetings', meetingData)
      set((state) => ({
        meetings: [...state.meetings, response.data.event],
        loading: false
      }))
      return response.data.event
    } catch (error) {
      set({ error: error.response?.data?.error || error.message, loading: false })
      throw error
    }
  },

  updateMeeting: async (eventId, meetingData) => {
    set({ loading: true, error: null })
    try {
      const response = await api.put(`/meetings/${eventId}`, meetingData)
      set((state) => ({
        meetings: state.meetings.map(m => m.id === eventId ? response.data.event : m),
        loading: false
      }))
      return response.data.event
    } catch (error) {
      set({ error: error.message, loading: false })
      throw error
    }
  },

  deleteMeeting: async (eventId) => {
    set({ loading: true, error: null })
    try {
      await api.delete(`/meetings/${eventId}`)
      set((state) => ({
        meetings: state.meetings.filter(m => m.id !== eventId),
        loading: false
      }))
    } catch (error) {
      set({ error: error.message, loading: false })
      throw error
    }
  },

  checkConflicts: async (eventId, startTime, endTime) => {
    try {
      const response = await api.get(`/meetings/${eventId}/conflicts`, {
        data: { start_time: startTime, end_time: endTime }
      })
      return response.data.conflicts
    } catch (error) {
      set({ error: error.message })
      return []
    }
  },

  clearError: () => set({ error: null })
}))
