# Quickstart Guide: Protected Dashboard Page

## Overview
This guide provides instructions for setting up and using the protected dashboard page with todo management functionality.

## Prerequisites
- Node.js 18+ (for frontend development)
- Next.js 14+
- Tailwind CSS configured
- Environment variables configured (NEXT_PUBLIC_API_BASE_URL)

## Setup Instructions

### 1. Clone and Navigate to Project
```bash
git clone <repository-url>
cd <project-directory>
```

### 2. Frontend Setup
```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install
# or
yarn install

# Set environment variables
# Create .env.local file with:
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

### 3. Running the Application
```bash
# From the frontend directory
npm run dev
# or
yarn dev
```

## Using the Dashboard

### 1. Accessing the Dashboard
The dashboard is located at `/dashboard` and is protected by authentication. Unauthenticated users will be redirected to the login page.

### 2. Viewing Todos
Once authenticated, the dashboard will display:
- List of user's todos with checkboxes, titles, priority badges, due dates, and delete buttons
- Color-coded priority badges (red for high, yellow for medium, green for low)
- Overdue due dates highlighted in red
- Loading skeletons while data is being fetched

### 3. Adding a New Todo
1. Click the "Add Todo" button
2. Fill in the form with:
   - Title (required)
   - Description (optional)
   - Priority (high, medium, low)
   - Due date (optional)
3. Submit the form to create the new todo

### 4. Managing Todos
- **Mark Complete**: Click the checkbox next to a todo to mark it as complete/incomplete
- **Edit Todo**: Click an edit button (if available) to modify a todo
- **Delete Todo**: Click the delete button to remove a todo

### 5. Form Validation
The add/edit forms use react-hook-form and zod for validation:
- Title is required and must be less than 200 characters
- Description is optional and limited to 500 characters
- Priority must be one of the allowed values
- Due date must be a valid date if provided

## Components Structure

### Main Components
- `DashboardPage`: Main page component that orchestrates the dashboard
- `TodoList`: Displays the list of todos
- `TodoItem`: Individual todo item with all interactive elements
- `TodoModal`: Modal form for adding/editing todos
- `ProtectedRoute`: Wrapper component to ensure authentication

### UI Components
- `PriorityBadge`: Displays color-coded priority badges
- `LoadingSkeleton`: Shows loading states while data is being fetched
- `ToastNotifications`: Handles success and error notifications

## API Integration

### API Client
The application uses an API client that automatically:
- Attaches JWT tokens to requests
- Handles authentication errors
- Provides consistent error handling

### Available Operations
- Fetch all user todos
- Create a new todo
- Update an existing todo
- Delete a todo

## Environment Variables

### Frontend
- `NEXT_PUBLIC_API_BASE_URL`: Base URL for API requests

## Troubleshooting

### Common Issues
1. **Dashboard not loading**: Verify authentication token is present in cookies
2. **API requests failing**: Check that NEXT_PUBLIC_API_BASE_URL is correctly set
3. **Form validation errors**: Ensure all required fields are filled correctly

### Authentication Issues
- If redirected to login unexpectedly, check that the JWT token is valid and not expired
- Verify that the token is being sent with API requests

## Security Notes
- The dashboard is protected and requires authentication
- All API requests include authentication headers
- User data is isolated based on user ID
- Form inputs are validated both client-side and server-side