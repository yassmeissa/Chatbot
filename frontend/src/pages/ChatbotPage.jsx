import React from 'react'
import ChatbotInterface from '../components/ChatbotInterface'

export default function ChatbotPage() {
  return (
    <div className="bg-gray-100 min-h-screen">
      <div className="max-w-6xl mx-auto p-4">
        <h1 className="text-3xl font-bold text-gray-900 mb-8">Assistant Réunions</h1>
        <ChatbotInterface />
      </div>
    </div>
  )
}
