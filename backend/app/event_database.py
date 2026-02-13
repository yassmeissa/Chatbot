import sqlite3
import os
import json
from datetime import datetime
from app.logger import setup_logger

logger = setup_logger(__name__)

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'events.db')

def init_db():
    """Initialize the database"""
    if not os.path.exists(DB_PATH):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                date TEXT NOT NULL,
                start_time TEXT,
                end_time TEXT,
                description TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                synced INTEGER DEFAULT 0,
                google_event_id TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
        logger.info("Database initialized")

class EventDatabase:
    """Local database to store events"""
    
    @staticmethod
    def create_event(title, date, start_time=None, end_time=None, description=None):
        """Create an event in the local database"""
        try:
            init_db()
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO events (title, date, start_time, end_time, description)
                VALUES (?, ?, ?, ?, ?)
            ''', (title, date, start_time, end_time, description))
            
            conn.commit()
            event_id = cursor.lastrowid
            conn.close()
            
            logger.info(f"Event created in database: ID {event_id}")
            return {
                'success': True,
                'event_id': event_id,
                'message': f"✅ Événement '{title}' enregistré pour {date}" + (f" à {start_time}" if start_time else "")
            }
        
        except Exception as e:
            logger.error(f"Error creating event: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    @staticmethod
    def get_events(date=None):
        """Get events from database"""
        try:
            init_db()
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            
            if date:
                cursor.execute('SELECT * FROM events WHERE date = ? ORDER BY start_time', (date,))
            else:
                cursor.execute('SELECT * FROM events ORDER BY date, start_time')
            
            events = cursor.fetchall()
            conn.close()
            
            return [dict(zip([col[0] for col in cursor.description], event)) for event in events]
        
        except Exception as e:
            logger.error(f"Error getting events: {str(e)}")
            return []
    
    @staticmethod
    def delete_event(event_id):
        """Delete an event"""
        try:
            init_db()
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM events WHERE id = ?', (event_id,))
            
            conn.commit()
            conn.close()
            
            logger.info(f"Event deleted: ID {event_id}")
            return {'success': True, 'message': 'Événement supprimé'}
        
        except Exception as e:
            logger.error(f"Error deleting event: {str(e)}")
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def list_all_events():
        """List all events"""
        try:
            init_db()
            conn = sqlite3.connect(DB_PATH)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM events ORDER BY date, start_time')
            
            events = [dict(row) for row in cursor.fetchall()]
            conn.close()
            
            return events
        
        except Exception as e:
            logger.error(f"Error listing events: {str(e)}")
            return []
