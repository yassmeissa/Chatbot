import React from 'react'
import { useNavigate } from 'react-router-dom'
import { useStore } from '../store'

export default function Navbar() {
  const navigate = useNavigate()
  const { logout } = useStore()

  const handleLogout = async () => {
    await logout()
    navigate('/login')
  }

  return (
    <nav className="bg-white shadow-sm">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16">
          <div className="flex items-center">
            <h1 className="text-xl font-bold text-gray-800">📅 Meeting Chatbot</h1>
          </div>
          <div className="flex items-center space-x-4">
            <a href="/dashboard" className="text-gray-600 hover:text-gray-900">Dashboard</a>
            <a href="/chatbot" className="text-gray-600 hover:text-gray-900">Chatbot</a>
            <a href="/meetings" className="text-gray-600 hover:text-gray-900">Réunions</a>
            <button
              onClick={handleLogout}
              className="px-4 py-2 text-sm font-medium text-white bg-red-600 rounded-md hover:bg-red-700"
            >
              Déconnexion
            </button>
          </div>
        </div>
      </div>
    </nav>
  )
}
