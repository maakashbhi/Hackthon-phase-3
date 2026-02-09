# AI-Powered Todo Chatbot - Phase 3

This document describes the AI-powered todo chatbot feature implemented in Phase 3 of the Hackathon II project.

## Features

- Natural language interface for managing todos
- AI-powered understanding of user commands
- Persistent conversation history
- Secure user authentication and data isolation
- Mobile-responsive chat interface

## Tech Stack

- **Backend**: FastAPI, SQLModel, OpenAI API
- **Frontend**: Next.js, TypeScript, Tailwind CSS
- **Database**: Neon PostgreSQL
- **AI**: OpenAI GPT with function calling
- **Authentication**: JWT tokens from Phase 2

## Setup Instructions

### Prerequisites

- Python 3.11+
- Node.js 18+
- OpenAI API key

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables in `.env`:
```env
DATABASE_URL=your_neon_postgres_url
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-3.5-turbo  # or gpt-4 if preferred
SECRET_KEY=your_secret_key_for_jwt
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

4. Run the backend server:
```bash
python -m uvicorn src.main:app --reload --port 8000
```

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Set up environment variables in `.env.local`:
```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

4. Run the frontend development server:
```bash
npm run dev
```

## Usage

1. Access the application at `http://localhost:3000`
2. Register and log in to your account
3. Navigate to the dashboard and click "AI Chat Assistant" or go directly to `/chat`
4. Interact with the AI assistant using natural language:
   - "Add a task to buy groceries"
   - "Show me my pending tasks"
   - "Mark task 3 as completed"
   - "Delete task 1"

## Architecture

### Backend Components

- `src/models/conversation.py`: Database models for conversations and messages
- `src/services/conversation_service.py`: Business logic for conversation management
- `src/api/chat_router.py`: API endpoints for chat functionality
- `src/utils/ai_agent.py`: AI agent implementation with OpenAI integration
- `src/utils/mcp_tools.py`: MCP tools for todo operations

### Frontend Components

- `src/components/chat/ChatInterface.tsx`: Main chat interface component
- `src/services/chatService.ts`: Service for API communication
- `src/pages/chat.tsx`: Chat page with authentication wrapper

## Security

- All chat endpoints require valid JWT authentication
- Users can only access their own conversations and todos
- Conversation data is properly isolated per user
- Input validation is performed on all endpoints

## Environment Variables

### Backend
- `OPENAI_API_KEY`: Required for AI functionality
- `OPENAI_MODEL`: OpenAI model to use (default: gpt-3.5-turbo)
- `DATABASE_URL`: Neon PostgreSQL connection string
- `SECRET_KEY`: JWT secret key
- `ALGORITHM`: JWT algorithm (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time

### Frontend
- `NEXT_PUBLIC_API_BASE_URL`: Backend API base URL

## API Endpoints

- `POST /chat/new` - Create a new conversation
- `GET /chat/conversations` - Get user's conversations
- `GET /chat/conversation/{id}` - Get messages in a conversation
- `POST /chat/conversation/{id}/message` - Send a message and get AI response
- `DELETE /chat/conversation/{id}` - Delete a conversation
- `PUT /chat/conversation/{id}/title` - Update conversation title

## Troubleshooting

### Common Issues

1. **OpenAI API errors**: Verify your API key is correct and has sufficient credits
2. **Database connection errors**: Check your Neon PostgreSQL connection string
3. **Authentication errors**: Ensure JWT tokens are properly set in requests
4. **CORS errors**: Verify backend CORS settings match your frontend origin

### Logging

The application logs important events to help with debugging. Check the server logs for:
- API request/response details
- AI agent interactions
- Database operations
- Authentication events