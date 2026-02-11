# Architecture & System Design

## 🏗️ System Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                      CLIENT BROWSER (Frontend)                   │
│                      ┌──────────────────────┐                   │
│                      │   React Application   │                   │
│                      │   - Pages             │                   │
│                      │   - Components        │                   │
│                      │   - Zustand Store     │                   │
│                      └──────────────────────┘                   │
└─────────────────────────────────────────────────────────────────┘
                              │
                    REST API  │  HTTP/HTTPS
                              │
┌─────────────────────────────────────────────────────────────────┐
│                    BACKEND SERVER (Flask)                        │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              Flask Application                           │  │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────────────┐ │  │
│  │  │ Auth Routes│  │Meeting Routes│  │ Chatbot Routes   │ │  │
│  │  │  (OAuth2)  │  │  (CRUD)     │  │ (NLP/Intent)     │ │  │
│  │  └────────────┘  └────────────┘  └────────────────────┘ │  │
│  └──────────────────────────────────────────────────────────┘  │
│                              │                                  │
│  ┌──────────────────────────┴──────────────────────────────┐  │
│  │              Service Layer                              │  │
│  │  ┌──────────────────┐        ┌──────────────────────┐  │  │
│  │  │ GoogleCalendarMgr│        │ MeetingChatbot       │  │  │
│  │  │  - get_auth_url  │        │  - extract_intent    │  │  │
│  │  │  - create_event  │        │  - extract_entities  │  │  │
│  │  │  - check_conflict│        │  - parse_datetime    │  │  │
│  │  │  - update_event  │        │  - generate_response │  │  │
│  │  │  - delete_event  │        │                      │  │  │
│  │  │  - get_events    │        │  (Regex-based NLP)   │  │  │
│  │  └──────────────────┘        └──────────────────────┘  │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              Cross-cutting Concerns                      │  │
│  │  ┌────────────┐  ┌──────────────┐  ┌───────────────────┐│  │
│  │  │   Logger   │  │   Config     │  │   Error Handlers  ││  │
│  │  │ (Rotating) │  │  (Dev/Prod)  │  │   (Flask)         ││  │
│  │  └────────────┘  └──────────────┘  └───────────────────┘│  │
│  └──────────────────────────────────────────────────────────┘  │
│                              │                                  │
│                  ┌───────────┴───────────┐                     │
│                  │                       │                     │
└──────────────────┼───────────────────────┼─────────────────────┘
                   │                       │
         ┌─────────▼──────┐      ┌─────────▼──────┐
         │ Google Calendar│      │  File System   │
         │     API        │      │  (Logs)        │
         │  (OAuth2 flow) │      │                │
         └────────────────┘      └────────────────┘
                   │
              Google Servers
```

## 🔄 Data Flow

### Meeting Creation Flow
```
1. User Input (Frontend)
   "Crée une réunion demain à 14:30 avec john@example.com"
         │
         ├─→ POST /api/chatbot/message
         │
2. Chatbot Processing (Backend)
   ├─→ extract_intent() → "create"
   ├─→ extract_entities() → {date: "demain", time: "14:30", attendees: [...]}
   ├─→ parse_datetime() → datetime object
         │
         └─→ POST /api/meetings
              │
3. Google Calendar Integration
   ├─→ check_conflict() → No conflicts
   └─→ create_event() → Google Calendar
         │
4. Response
   └─→ Event created + Invitations sent
```

### Authentication Flow
```
1. User clicks "Login with Google"
         │
         └─→ GET /api/auth/login
             ├─→ Get OAuth2 URL
             └─→ Redirect to Google Login
              
2. Google Authentication
   └─→ User grants permissions
   
3. Google Redirect
   └─→ GET /api/auth/callback?code=xxx
       ├─→ Exchange code for token
       ├─→ Store in session
       └─→ Redirect to dashboard
       
4. Protected Routes
   └─→ Session token → Access granted
```

## 📦 Component Interactions

```
Frontend (React)
├── App.jsx (Router)
├── Pages
│   ├── LoginPage → calls useStore.login()
│   ├── DashboardPage → calls useStore.fetchMeetings()
│   ├── ChatbotPage → calls chatbotService.processMessage()
│   └── MeetingsPage → calls useStore.createMeeting/updateMeeting/deleteMeeting
│
└── Components
    ├── Navbar → calls useStore.logout()
    ├── ChatbotInterface → calls chatbotService
    ├── MeetingCard → displays meeting data
    └── MeetingForm → submits meeting data

Store (Zustand)
├── State: isAuthenticated, meetings, loading, error
├── Actions: login, logout, checkAuth
├── API Calls: fetchMeetings, createMeeting, updateMeeting, deleteMeeting, checkConflicts
└── → API Service (axios instance)

API Service
├── baseURL: /api
├── withCredentials: true
└── Interceptors for auth errors
```

## 🗂️ Database Schema (Conceptual)

```
Google Calendar Events (No local DB - uses Google Calendar as database)

Event {
  id: string
  summary: string (title)
  description: string
  start: {
    dateTime: ISO8601
    timeZone: string
  }
  end: {
    dateTime: ISO8601
    timeZone: string
  }
  attendees: [{
    email: string
    responseStatus: string
  }]
  reminders: {
    overrides: [{
      method: email|popup
      minutes: number
    }]
  }
  organizer: {
    email: string
    displayName: string
  }
}

Session Data (Server-side, encrypted)
{
  user_authenticated: boolean
  google_token: {
    token: string
    refresh_token: string
    token_uri: string
    client_id: string
    client_secret: string
    scopes: array
  }
  oauth_state: string
}
```

## 🔌 API Contract

### Request/Response Format

**Meeting Create Request**
```json
POST /api/meetings
{
  "title": "Team Standup",
  "description": "Daily sync",
  "start_time": "2025-02-12T14:00:00+00:00",
  "end_time": "2025-02-12T14:30:00+00:00",
  "attendees": ["john@example.com", "marie@example.com"]
}
```

**Meeting Create Response**
```json
{
  "event": {
    "id": "event123",
    "summary": "Team Standup",
    "description": "Daily sync",
    "start": {"dateTime": "2025-02-12T14:00:00+00:00"},
    "end": {"dateTime": "2025-02-12T14:30:00+00:00"},
    "attendees": [{...}],
    "reminders": {...}
  }
}
```

**Error Response**
```json
{
  "error": "Conflicts detected",
  "conflicts": [
    {
      "title": "1:1 Meeting",
      "start": "2025-02-12T14:00:00+00:00",
      "end": "2025-02-12T15:00:00+00:00"
    }
  ]
}
```

## 🛡️ Security Architecture

```
Authentication Layer
├── OAuth2 (Google)
│   └── Secure token exchange
│
Session Management
├── Encrypted session cookies
├── HTTPONLY flag
├── SAMESITE=Lax
└── Secure in production
│
CORS Protection
├── Whitelist frontend URL
└── Credentials required
│
Error Handling
├── No sensitive data in errors
└── Logging without PII
```

## ⚡ Performance Optimization

```
Frontend
├── Code splitting (React Router lazy loading)
├── Component memoization
├── Zustand for minimal re-renders
├── CSS-in-JS with Tailwind
└── Axios response caching

Backend
├── Query optimization (Google Calendar API)
├── Connection pooling (if using DB)
├── Caching layer (if added)
├── Rate limiting (if needed)
└── Async request handling

Logging
├── Rotating file handlers (10MB)
├── Structured logs (easy parsing)
├── Appropriate log levels
└── No sensitive data logged
```

## 🔄 Deployment Architecture

```
Development
├── Local Python venv
├── Local Node dev server (Vite)
└── Google Calendar API (test account)

Production (Docker)
├── Backend Container
│   └── Gunicorn + Flask
├── Frontend Container
│   └── Nginx (static) or Node (SSR)
├── Google Calendar API (production account)
└── Environment variables (secrets)
```

## 📊 Technology Decisions

| Decision | Reasoning |
|----------|-----------|
| Flask | Lightweight, flexible, Python |
| React | Component-based, ecosystem |
| Tailwind | Utility-first, fast development |
| Zustand | Simple state management |
| Google Calendar API | Direct calendar integration |
| Regex NLP | Simple and maintainable |
| SQLite (optional) | Lightweight local DB |
| Docker | Easy deployment |

## 🚀 Scalability Considerations

```
Current: Single process, suitable for < 1000 users

For scaling:
├── Horizontal: Multiple Flask instances + load balancer
├── Database: Move from session to persistent DB
├── Cache: Redis for session & API response caching
├── Queue: Celery for async tasks (invitations, reminders)
├── Frontend: CDN for static assets
└── Monitoring: Prometheus + Grafana for metrics
```

## 📈 Monitoring & Logging

```
Application Logs (Local)
├── File: logs/chatbot_YYYYMMDD.log
├── Rotation: 10MB per file
├── Format: timestamp - logger - level - message
└── Retention: 10 days

Error Tracking
├── Python exceptions logged
├── HTTP status codes recorded
└── External API errors handled

Performance Metrics
├── Request duration
├── API response times
├── Error rates
└── User activity

Optional (Production):
├── Loki (logs aggregation)
├── Prometheus (metrics)
└── Grafana (dashboards)
```

---

This architecture provides:
✅ Separation of concerns  
✅ Clear data flow  
✅ Security by default  
✅ Easy to test  
✅ Scalable foundation  
✅ Maintainable codebase  
