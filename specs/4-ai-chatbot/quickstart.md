# Quick Start: AI Chatbot Development

## Prerequisites
- Python 3.11+
- Node.js 18+
- OpenAI API key
- Neon PostgreSQL database

## Setup

1. Clone the repository:
```bash
git clone <repo-url>
cd phase-ii
```

2. Set up the backend:
```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your database URL and OpenAI API key
```

3. Set up the frontend:
```bash
cd ../frontend
npm install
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

## Development Tasks

1. Implement conversation persistence models
2. Create MCP tools for todo operations
3. Set up OpenAI agent with function calling
4. Develop chat UI component
5. Integrate frontend with backend API
6. Test security and user scoping
7. Optimize performance and add loading states

## Testing

1. Manual E2E tests:
   - "add task buy milk tomorrow high" → check DB & chat confirmation
   - "list pending tasks" → shows correct filtered list
   - "complete task 1" → status changes to completed
   - Ambiguous: "add task" → asks for details
   - Wrong ID: "delete task 999" → "not found" message
   - Cross-user test: user A cannot see/edit user B todos

2. API testing with Postman or curl
3. Edge case testing (empty input, network errors, etc.)

## Deployment

1. Set environment variables in your hosting platform
2. Deploy backend to Render/Railway
3. Deploy frontend to Vercel
4. Monitor API usage and costs