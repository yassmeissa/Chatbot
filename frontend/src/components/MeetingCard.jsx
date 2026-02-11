import React, { useState, useEffect } from 'react'
import { useStore } from '../store'
import { format, parseISO } from 'date-fns'
import { fr } from 'date-fns/locale'

export default function MeetingCard({ meeting, onEdit, onDelete }) {
  const formatDateTime = (dateTime) => {
    try {
      return format(parseISO(dateTime), "d MMM yyyy 'à' HH:mm", { locale: fr })
    } catch {
      return dateTime
    }
  }

  return (
    <div className="bg-white rounded-lg shadow p-6 mb-4">
      <div className="flex justify-between items-start">
        <div className="flex-1">
          <h3 className="text-lg font-semibold text-gray-900">{meeting.summary}</h3>
          <p className="text-gray-600 mt-2">{meeting.description}</p>
          <div className="mt-4 space-y-2">
            <p className="text-sm text-gray-500">
              <strong>Début:</strong> {formatDateTime(meeting.start.dateTime)}
            </p>
            <p className="text-sm text-gray-500">
              <strong>Fin:</strong> {formatDateTime(meeting.end.dateTime)}
            </p>
            {meeting.attendees && meeting.attendees.length > 0 && (
              <p className="text-sm text-gray-500">
                <strong>Participants:</strong> {meeting.attendees.map(a => a.email).join(', ')}
              </p>
            )}
          </div>
        </div>
        <div className="flex space-x-2">
          <button
            onClick={() => onEdit(meeting)}
            className="px-3 py-1 text-sm bg-blue-500 text-white rounded hover:bg-blue-600"
          >
            Modifier
          </button>
          <button
            onClick={() => onDelete(meeting.id)}
            className="px-3 py-1 text-sm bg-red-500 text-white rounded hover:bg-red-600"
          >
            Supprimer
          </button>
        </div>
      </div>
    </div>
  )
}
