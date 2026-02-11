import api from './api'

export const chatbotService = {
  processMessage: async (message) => {
    const response = await api.post('/chatbot/message', { message })
    return response.data
  },

  getHelp: async () => {
    const response = await api.get('/chatbot/help')
    return response.data.help
  }
}

export default chatbotService
