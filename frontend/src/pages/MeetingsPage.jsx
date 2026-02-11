import React, { useState, useEffect } from 'react'
import { useStore } from '../store'
import MeetingCard from '../components/MeetingCard'
import MeetingForm from '../components/MeetingForm'

export default function MeetingsPage() {
  const { fetchMeetings, meetings, loading, createMeeting, updateMeeting, deleteMeeting, error, clearError } = useStore()
  const [showForm, setShowForm] = useState(false)
  const [editingMeeting, setEditingMeeting] = useState(null)

  useEffect(() => {
    fetchMeetings()
  }, [fetchMeetings])

  const handleCreateMeeting = async (data) => {
    try {
      await createMeeting(data)
      setShowForm(false)
      setEditingMeeting(null)
    } catch (err) {
      console.error('Error creating meeting:', err)
    }
  }

  const handleUpdateMeeting = async (data) => {
    try {
      await updateMeeting(editingMeeting.id, data)
      setEditingMeeting(null)
      setShowForm(false)
    } catch (err) {
      console.error('Error updating meeting:', err)
    }
  }

  const handleDeleteMeeting = async (eventId) => {
    if (window.confirm('Êtes-vous sûr de vouloir supprimer cette réunion?')) {
      try {
        await deleteMeeting(eventId)
      } catch (err) {
        console.error('Error deleting meeting:', err)
      }
    }
  }

  const handleEditMeeting = (meeting) => {
    setEditingMeeting(meeting)
    setShowForm(true)
  }

  return (
    <div className="min-h-screen bg-gray-100 py-12 px-4">
      <div className="max-w-4xl mx-auto">
        <div className="flex justify-between items-center mb-8">
          <h1 className="text-3xl font-bold text-gray-900">Mes Réunions</h1>
          <button
            onClick={() => {
              setShowForm(!showForm)
              setEditingMeeting(null)
            }}
            className="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700"
          >
            {showForm ? 'Fermer' : 'Nouvelle réunion'}
          </button>
        </div>

        {error && (
          <div className="mb-4 p-4 bg-red-50 border border-red-200 text-red-700 rounded">
            {error}
            <button
              onClick={clearError}
              className="ml-4 text-red-600 hover:text-red-800 underline"
            >
              Fermer
            </button>
          </div>
        )}

        {showForm && (
          <div className="mb-8">
            <MeetingForm
              onSubmit={editingMeeting ? handleUpdateMeeting : handleCreateMeeting}
              initialData={editingMeeting}
            />
          </div>
        )}

        <div>
          {loading ? (
            <p className="text-gray-500 text-center py-8">Chargement...</p>
          ) : meetings.length === 0 ? (
            <div className="bg-white rounded-lg shadow p-8 text-center">
              <p className="text-gray-500 mb-4">Aucune réunion trouvée</p>
              <button
                onClick={() => setShowForm(true)}
                className="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
              >
                Créer la première réunion
              </button>
            </div>
          ) : (
            <div>
              {meetings.map((meeting) => (
                <MeetingCard
                  key={meeting.id}
                  meeting={meeting}
                  onEdit={handleEditMeeting}
                  onDelete={handleDeleteMeeting}
                />
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
