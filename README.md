# Hackathon II - Phase 3: AI-Powered Todo Chatbot

## Overview

This project implements an AI-powered todo chatbot that allows users to manage their todos through natural language commands. The application is built on top of Phase 2's secure todo app with authentication and database models.

## Features

- Secure user authentication (register/login/logout)
- Todo management (create, read, update, delete)
- AI-powered chat interface for natural language todo management
- Persistent conversation history
- Mobile-responsive design

## Tech Stack

- **Backend**: FastAPI, SQLModel, PostgreSQL (Neon)
- **Frontend**: Next.js 14, TypeScript, Tailwind CSS
- **AI**: OpenAI GPT with function calling
- **Authentication**: JWT tokens
- **UI Components**: shadcn/ui

## Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- OpenAI API key
- Neon PostgreSQL database

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd phase-ii
```

2. Set up the backend:
```bash
cd backend
pip install -r requirements.txt

# Copy and edit environment variables
cp .env.example .env
# Edit .env with your database URL and OpenAI API key
```

3. Set up the frontend:
```bash
cd ../frontend
npm install

# Copy and edit environment variables
cp .env.local.example .env.local
# Edit NEXT_PUBLIC_API_BASE_URL if needed
```

4. Start the backend server:
```bash
cd ../backend
python -m uvicorn src.main:app --reload --port 8000
```

5. In a new terminal, start the frontend:
```bash
cd ../frontend
npm run dev
```

6. Access the application at `http://localhost:3000`

## Usage

1. Visit `http://localhost:3000` in your browser
2. Register for a new account or log in if you already have one
3. On the dashboard, you can manage todos using the traditional UI
4. Click "AI Chat Assistant" to access the natural language todo manager
5. Use natural language to manage your todos:
   - "Add a task to buy milk tomorrow"
   - "Show me my high priority tasks"
   - "Mark the first task as completed"
   - "Delete the third task"

## Architecture

### Backend Structure
```
backend/
├── src/
│   ├── api/           # API routes (auth, todos, chat)
│   ├── models/        # Database models (user, todo, conversation)
│   ├── services/      # Business logic
│   ├── utils/         # Utilities (AI agent, tools)
│   ├── config.py      # Configuration
│   └── database.py    # Database setup
├── tests/             # Test files
├── requirements.txt   # Python dependencies
└── run.py             # Application entry point
```

### Frontend Structure
```
frontend/
├── src/
│   ├── components/    # React components
│   │   ├── chat/      # Chat interface components
│   │   └── todo/      # Todo components
│   ├── pages/         # Next.js pages
│   ├── services/      # API services
│   ├── hooks/         # Custom hooks
│   └── utils/         # Utility functions
├── package.json       # Node.js dependencies
└── next.config.js     # Next.js configuration
```

## Environment Variables

### Backend (.env)
```env
DATABASE_URL=your_neon_postgres_url
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-3.5-turbo  # or gpt-4
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

## API Endpoints

### Authentication
- `POST /auth/signup` - Register new user
- `POST /auth/login` - Login user
- `POST /auth/logout` - Logout user

### Todos
- `GET /todos` - Get user's todos
- `POST /todos` - Create new todo
- `GET /todos/{id}` - Get specific todo
- `PUT /todos/{id}` - Update todo
- `DELETE /todos/{id}` - Delete todo

### Chat
- `POST /chat/new` - Create new conversation
- `GET /chat/conversations` - Get user's conversations
- `GET /chat/conversation/{id}` - Get conversation messages
- `POST /chat/conversation/{id}/message` - Send message and get AI response
- `DELETE /chat/conversation/{id}` - Delete conversation

## Development

### Running Tests
Backend tests:
```bash
cd backend
pytest
```

### Adding New Features
1. Create feature specifications in the `specs/` directory
2. Follow the Spec-Driven Development approach
3. Implement backend functionality first
4. Add frontend components
5. Write tests for new functionality
6. Update documentation

## Deployment

### Backend (Render/Railway)
1. Set environment variables in your hosting platform
2. Deploy using the platform's deployment process

### Frontend (Vercel)
1. Connect your repository to Vercel
2. Set environment variables in Vercel dashboard
3. Deploy automatically on push to main branch

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support, please open an issue in the GitHub repository.