# API Contracts: Todo Dashboard Operations

## Todo Endpoints

### GET /todos
Retrieve the current user's todos.

#### Request Headers
```
Authorization: Bearer {access_token}
```

#### Query Parameters
- `limit` (optional): Maximum number of todos to return (default: 50, max: 100)
- `offset` (optional): Number of todos to skip (for pagination)
- `status` (optional): Filter by status ('pending', 'completed')
- `priority` (optional): Filter by priority ('high', 'medium', 'low')

#### Response (Success - 200 OK)
```json
{
  "success": true,
  "data": {
    "todos": [
      {
        "id": 1,
        "title": "Sample Todo",
        "description": "Sample description",
        "priority": "medium",
        "due_date": "2023-12-31T10:00:00Z",
        "status": "pending",
        "user_id": 1,
        "created_at": "2023-11-20T15:30:00Z",
        "updated_at": "2023-11-20T15:30:00Z"
      }
    ],
    "total_count": 1,
    "limit": 50,
    "offset": 0
  }
}
```

#### Response (Error - 401 Unauthorized)
```json
{
  "success": false,
  "error": "Not authenticated"
}
```

### POST /todos
Create a new todo for the current user.

#### Request Headers
```
Authorization: Bearer {access_token}
Content-Type: application/json
```

#### Request Body
```json
{
  "title": "New Todo",
  "description": "Todo description",
  "priority": "high",
  "due_date": "2023-12-31T10:00:00Z",
  "status": "pending"
}
```

#### Response (Success - 201 Created)
```json
{
  "success": true,
  "data": {
    "todo": {
      "id": 2,
      "title": "New Todo",
      "description": "Todo description",
      "priority": "high",
      "due_date": "2023-12-31T10:00:00Z",
      "status": "pending",
      "user_id": 1,
      "created_at": "2023-11-20T15:30:00Z",
      "updated_at": "2023-11-20T15:30:00Z"
    }
  }
}
```

#### Response (Error - 400 Bad Request)
```json
{
  "success": false,
  "error": "Validation error",
  "details": [
    {
      "field": "title",
      "message": "Title is required and must be less than 200 characters"
    }
  ]
}
```

#### Response (Error - 401 Unauthorized)
```json
{
  "success": false,
  "error": "Not authenticated"
}
```

### GET /todos/{id}
Retrieve a specific todo belonging to the current user.

#### Path Parameters
- `id`: The ID of the todo to retrieve

#### Request Headers
```
Authorization: Bearer {access_token}
```

#### Response (Success - 200 OK)
```json
{
  "success": true,
  "data": {
    "todo": {
      "id": 1,
      "title": "Sample Todo",
      "description": "Sample description",
      "priority": "medium",
      "due_date": "2023-12-31T10:00:00Z",
      "status": "pending",
      "user_id": 1,
      "created_at": "2023-11-20T15:30:00Z",
      "updated_at": "2023-11-20T15:30:00Z"
    }
  }
}
```

#### Response (Error - 401 Unauthorized)
```json
{
  "success": false,
  "error": "Not authenticated"
}
```

#### Response (Error - 403 Forbidden)
```json
{
  "success": false,
  "error": "Not authorized to access this todo"
}
```

#### Response (Error - 404 Not Found)
```json
{
  "success": false,
  "error": "Todo not found"
}
```

### PUT /todos/{id}
Update a specific todo belonging to the current user.

#### Path Parameters
- `id`: The ID of the todo to update

#### Request Headers
```
Authorization: Bearer {access_token}
Content-Type: application/json
```

#### Request Body
```json
{
  "title": "Updated Todo",
  "status": "completed"
}
```

#### Response (Success - 200 OK)
```json
{
  "success": true,
  "data": {
    "todo": {
      "id": 1,
      "title": "Updated Todo",
      "description": "Sample description",
      "priority": "medium",
      "due_date": "2023-12-31T10:00:00Z",
      "status": "completed",
      "user_id": 1,
      "created_at": "2023-11-20T15:30:00Z",
      "updated_at": "2023-11-20T16:00:00Z"
    }
  }
}
```

#### Response (Error - 400 Bad Request)
```json
{
  "success": false,
  "error": "Validation error",
  "details": [
    {
      "field": "status",
      "message": "Status must be 'pending' or 'completed'"
    }
  ]
}
```

#### Response (Error - 401 Unauthorized)
```json
{
  "success": false,
  "error": "Not authenticated"
}
```

#### Response (Error - 403 Forbidden)
```json
{
  "success": false,
  "error": "Not authorized to access this todo"
}
```

#### Response (Error - 404 Not Found)
```json
{
  "success": false,
  "error": "Todo not found"
}
```

### DELETE /todos/{id}
Delete a specific todo belonging to the current user.

#### Path Parameters
- `id`: The ID of the todo to delete

#### Request Headers
```
Authorization: Bearer {access_token}
```

#### Response (Success - 200 OK)
```json
{
  "success": true,
  "data": {
    "message": "Todo deleted successfully"
  }
}
```

#### Response (Error - 401 Unauthorized)
```json
{
  "success": false,
  "error": "Not authenticated"
}
```

#### Response (Error - 403 Forbidden)
```json
{
  "success": false,
  "error": "Not authorized to access this todo"
}
```

#### Response (Error - 404 Not Found)
```json
{
  "success": false,
  "error": "Todo not found"
}
```

## Error Response Format
All error responses follow this format:
```json
{
  "success": false,
  "error": "Error message",
  "details": [
    {
      "field": "field_name",
      "message": "Field-specific error message"
    }
  ]
}
```

## Authentication Requirements
All endpoints require a valid JWT token in the Authorization header. The token must be validated and the user identified to ensure proper data isolation.