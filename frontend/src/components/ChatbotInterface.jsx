import React, { useState, useEffect, useRef } from 'react'
import chatbotService from '../services/chatbot'

export default function ChatbotInterface() {
  const [messages, setMessages] = useState([
    { type: 'bot', text: 'Bonjour! Je suis un assistant pour gérer vos réunions. Comment puis-je vous aider?' }
  ])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const [help, setHelp] = useState(null)
  const messagesEndRef = useRef(null)

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  const handleSendMessage = async (e) => {
    e.preventDefault()
    if (!input.trim()) return

    // Add user message
    setMessages(prev => [...prev, { type: 'user', text: input }])
    setInput('')
    setLoading(true)

    try {
      const response = await chatbotService.processMessage(input)
      setMessages(prev => [...prev, {
        type: 'bot',
        text: response.message,
        intent: response.intent,
        entities: response.entities
      }])
    } catch (error) {
      setMessages(prev => [...prev, {
        type: 'bot',
        text: 'Désolé, une erreur est survenue. Veuillez réessayer.'
      }])
    } finally {
      setLoading(false)
    }
  }

  const handleGetHelp = async () => {
    try {
      const helpText = await chatbotService.getHelp()
      setHelp(helpText)
    } catch (error) {
      console.error('Error getting help:', error)
    }
  }

  return (
    <div className="flex h-screen bg-gray-100">
      <div className="flex-1 flex flex-col max-w-2xl mx-auto w-full bg-white">
        {/* Messages */}
        <div className="flex-1 overflow-y-auto p-4 space-y-4">
          {messages.map((msg, idx) => (
            <div
              key={idx}
              className={`flex ${msg.type === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              <div
                className={`max-w-xs px-4 py-2 rounded-lg ${
                  msg.type === 'user'
                    ? 'bg-blue-500 text-white'
                    : 'bg-gray-200 text-gray-900'
                }`}
              >
                <p className="text-sm">{msg.text}</p>
                {msg.entities && (
                  <div className="text-xs mt-2 opacity-75">
                    {msg.entities.date && <p>📅 {msg.entities.date}</p>}
                    {msg.entities.start_time && <p>🕐 {msg.entities.start_time}</p>}
                    {msg.entities.attendees.length > 0 && <p>👥 {msg.entities.attendees.join(', ')}</p>}
                  </div>
                )}
              </div>
            </div>
          ))}
          <div ref={messagesEndRef} />
        </div>

        {/* Input */}
        <div className="border-t p-4 space-y-4">
          <form onSubmit={handleSendMessage} className="flex space-x-2">
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Tapez votre message..."
              disabled={loading}
              className="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 disabled:opacity-50"
            />
            <button
              type="submit"
              disabled={loading}
              className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50"
            >
              {loading ? 'En cours...' : 'Envoyer'}
            </button>
            <button
              type="button"
              onClick={handleGetHelp}
              className="px-4 py-2 bg-gray-600 text-white rounded-lg hover:bg-gray-700"
            >
              Aide
            </button>
          </form>

          {help && (
            <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
              <h3 className="font-semibold text-blue-900 mb-2">Commandes disponibles:</h3>
              <pre className="text-sm text-blue-800 whitespace-pre-wrap">{help}</pre>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
