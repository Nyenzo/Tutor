# Python Tutor Backend

Flask-based REST API for the Python Tutor application with Firebase/Firestore integration.

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Firebase project with Firestore enabled
- Firebase service account credentials JSON file

### Installation

1. **Install dependencies:**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Set up environment variables:**
   ```bash
   cp .env.example .env
   ```

3. **Edit `.env` file:**
   - Set `FIREBASE_CREDENTIALS_PATH` to your Firebase service account key JSON file
   - Set `FIRESTORE_APP_ID` to your application identifier
   - Configure `CORS_ORIGINS` for allowed frontend origins

4. **Place your Firebase credentials:**
   - Download service account key from Firebase Console
   - Save as `serviceAccountKey.json` in the backend directory
   - **IMPORTANT:** This file is in .gitignore - never commit it!

### Running the Server

**Development mode:**
```bash
python app.py
```

Server will run on `http://localhost:5000`

**With specific environment:**
```bash
FLASK_ENV=development python app.py
```

### Testing

Run tests with pytest:
```bash
pytest
```

With coverage:
```bash
pytest --cov=. --cov-report=html
```

## 📁 Project Structure

```
backend/
├── app.py                      # Main Flask application
├── config.py                   # Configuration management
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── .gitignore                 # Git ignore patterns
│
├── middleware/                # Flask middleware
│   ├── __init__.py
│   └── auth.py               # Firebase authentication decorators
│
├── models/                    # Data models (documentation only - using Firestore)
│
├── routes/                    # API route blueprints
│   ├── __init__.py
│   ├── courses.py            # Course endpoints
│   ├── lessons.py            # Lesson endpoints
│   ├── progress.py           # Progress tracking
│   ├── practicals.py         # Code execution
│   ├── quizzes.py            # Quiz endpoints
│   └── flashcards.py         # Flashcard/spaced repetition
│
├── services/                  # Business logic layer
│   ├── __init__.py
│   ├── firestore_service.py  # Database operations
│   ├── course_service.py     # Course/lesson management
│   ├── progress_service.py   # Progress tracking
│   ├── practical_service.py  # Code execution
│   ├── quiz_service.py       # Quiz validation
│   └── flashcard_service.py  # Spaced repetition
│
├── utils/                     # Utility functions
│   ├── __init__.py
│   ├── response_formatter.py # Standardized API responses
│   └── date_helper.py        # Date/time utilities
│
└── tests/                     # Unit tests
    └── (test files TBD)
```

## 🔌 API Endpoints

### Courses
- `GET /api/courses` - Get all courses
- `GET /api/courses/{id}` - Get course details
- `GET /api/courses/{id}/lessons` - Get lessons for course
- `GET /api/courses/{id}/statistics` - Get course statistics
- `GET /api/courses/search?q={query}` - Search lessons

### Lessons
- `GET /api/lessons/{id}` - Get lesson details

### Progress (Authenticated)
- `GET /api/progress` - Get all user progress
- `GET /api/progress/lessons/{id}` - Get lesson progress
- `POST /api/progress/lessons/{id}/access` - Record lesson access
- `POST /api/progress/lessons/{id}/time` - Update time spent
- `POST /api/progress/lessons/{id}/complete` - Mark complete
- `POST /api/progress/lessons/{id}/practical` - Update practical status
- `POST /api/progress/lessons/{id}/quiz` - Update quiz result
- `GET /api/progress/courses/{id}` - Get course progress
- `GET /api/progress/stale` - Get stale lessons (24h+ inactive)

### Practicals (Authenticated)
- `GET /api/practicals/lessons/{id}` - Get lesson practical
- `GET /api/practicals/{id}` - Get practical by ID
- `POST /api/practicals/execute` - Execute code
- `POST /api/practicals/{id}/validate` - Validate solution
- `GET /api/practicals/{id}/hints/{index}` - Get hint
- `GET /api/practicals/{id}/solution` - Get solution

### Quizzes (Authenticated)
- `GET /api/quizzes/lessons/{id}` - Get lesson quiz
- `GET /api/quizzes/{id}` - Get quiz by ID
- `POST /api/quizzes/{id}/submit` - Submit answers
- `GET /api/quizzes/{id}/statistics` - Get quiz stats

### Flashcards (Authenticated)
- `GET /api/flashcards/lessons/{id}` - Get lesson flashcards
- `GET /api/flashcards/{id}` - Get flashcard by ID
- `GET /api/flashcards/due` - Get due flashcards
- `POST /api/flashcards/{id}/review` - Record review
- `GET /api/flashcards/statistics` - Get user statistics
- `POST /api/flashcards/{id}/reset` - Reset flashcard
- `GET /api/flashcards/{id}/state` - Get user state

## 🔐 Authentication

All authenticated endpoints require a Firebase ID token in the Authorization header:

```
Authorization: Bearer <firebase-id-token>
```

The `@require_auth` decorator automatically:
1. Validates the Firebase token
2. Extracts the user ID
3. Injects `user_id` as the first parameter to the route handler

## 🏗️ Architecture

### Services Layer
Business logic is organized into service classes:
- **FirestoreService**: Singleton database layer with CRUD operations
- **CourseService**: Course and lesson management
- **ProgressService**: User progress tracking and 24-hour reminder system
- **PracticalService**: Code execution with RestrictedPython sandboxing
- **QuizService**: Quiz retrieval and answer validation
- **FlashcardService**: Spaced repetition algorithm implementation

### Middleware
- **auth.py**: Firebase authentication with `@require_auth` and `@optional_auth` decorators

### Utilities
- **response_formatter.py**: Standardized JSON responses
- **date_helper.py**: Date/time helpers for reminder system

## 🔥 Firestore Collections

See `../ARCHITECTURE.md` for complete data model documentation.

**Public Collections:**
- `courses` - Course metadata
- `lessons` - Lesson content
- `practicals` - Coding challenges
- `quizzes` - Quiz questions
- `flashcards` - Flashcard content

**User-Specific Collections:**
- `artifacts/{app_id}/users/{user_id}/user_progress` - Lesson progress
- `artifacts/{app_id}/users/{user_id}/user_flashcards` - Flashcard state

## 🚢 Deployment

### Using Gunicorn (Production)

```bash
gunicorn -w 4 -b 0.0.0.0:8000 app:create_app()
```

### Using Docker

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8000", "app:create_app()"]
```

### Cloud Deployment Options

- **Google Cloud Run**: Container-based, auto-scaling
- **Heroku**: Simple Git-based deployment
- **Azure App Service**: Enterprise-grade hosting
- **AWS Elastic Beanstalk**: Managed Python environment

See `../IMPLEMENTATION_GUIDE.md` for detailed deployment instructions.

## 📝 Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `FIREBASE_CREDENTIALS_PATH` | Path to Firebase service account JSON | Yes |
| `FIRESTORE_APP_ID` | Application identifier for Firestore paths | Yes |
| `CORS_ORIGINS` | Allowed CORS origins (comma-separated) | Yes |
| `SECRET_KEY` | Flask secret key (production only) | Production |
| `PORT` | Server port | No (default: 5000) |
| `FLASK_ENV` | Environment (development/production/testing) | No |

## 🛡️ Security Features

1. **Firebase Authentication**: JWT token verification
2. **RestrictedPython**: Sandboxed code execution
3. **CORS Configuration**: Controlled cross-origin access
4. **Service Account**: Secure Firestore access
5. **Environment Variables**: Sensitive data not in code
6. **.gitignore**: Credentials never committed

## 🐛 Debugging

Enable debug logging:
```python
logging.basicConfig(level=logging.DEBUG)
```

Check Firestore connection:
```bash
curl http://localhost:5000/health
```

Test authentication:
```bash
curl -H "Authorization: Bearer <token>" http://localhost:5000/api/progress
```

## 📚 Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Firebase Admin SDK](https://firebase.google.com/docs/admin/setup)
- [Firestore Documentation](https://firebase.google.com/docs/firestore)
- [RestrictedPython](https://restrictedpython.readthedocs.io/)
