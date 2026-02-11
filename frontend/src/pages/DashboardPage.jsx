import React, { useEffect } from 'react'
import { useStore } from '../store'

export default function DashboardPage() {
  const { fetchMeetings, meetings, loading } = useStore()

  useEffect(() => {
    fetchMeetings()
  }, [])

  return (
    <div className="min-h-screen bg-gray-100 py-12 px-4">
      <div className="max-w-6xl mx-auto">
        <h1 className="text-3xl font-bold text-gray-900 mb-8">Dashboard</h1>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <div className="bg-white rounded-lg shadow p-6">
            <h3 className="text-gray-500 text-sm font-medium">Total Réunions</h3>
            <p className="text-3xl font-bold text-gray-900 mt-2">{meetings.length}</p>
          </div>
          <div className="bg-white rounded-lg shadow p-6">
            <h3 className="text-gray-500 text-sm font-medium">Aujourd'hui</h3>
            <p className="text-3xl font-bold text-gray-900 mt-2">
              {meetings.filter(m => new Date(m.start.dateTime).toDateString() === new Date().toDateString()).length}
            </p>
          </div>
          <div className="bg-white rounded-lg shadow p-6">
            <h3 className="text-gray-500 text-sm font-medium">Cette semaine</h3>
            <p className="text-3xl font-bold text-gray-900 mt-2">
              {meetings.filter(m => {
                const date = new Date(m.start.dateTime)
                const today = new Date()
                const weekEnd = new Date(today.getTime() + 7 * 24 * 60 * 60 * 1000)
                return date >= today && date <= weekEnd
              }).length}
            </p>
          </div>
        </div>

        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-xl font-bold text-gray-900 mb-4">Prochaines réunions</h2>
          {loading ? (
            <p className="text-gray-500">Chargement...</p>
          ) : meetings.length === 0 ? (
            <p className="text-gray-500">Aucune réunion prévue</p>
          ) : (
            <div className="space-y-2">
              {meetings.slice(0, 5).map((meeting) => (
                <div key={meeting.id} className="flex justify-between items-center p-4 border border-gray-200 rounded">
                  <div>
                    <p className="font-medium text-gray-900">{meeting.summary}</p>
                    <p className="text-sm text-gray-500">
                      {new Date(meeting.start.dateTime).toLocaleString('fr-FR')}
                    </p>
                  </div>
                  <a href="/chatbot" className="text-blue-600 hover:text-blue-800">Gérer →</a>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
