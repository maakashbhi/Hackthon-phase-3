# API Contract: AI Chatbot Endpoints

## Overview
This document defines the API contracts for the AI-powered chatbot functionality, including request/response schemas and authentication requirements.

## Authentication
All endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer <jwt-token>
```

## Endpoints

### Create New Conversation
- **POST** `/chat/new`
- **Description**: Creates a new conversation for the authenticated user
- **Request Body**:
```json
{
  "title": "string (max 200 chars)"
}
```
- **Response**:
```json
{
  "success": true,
  "data": {
    "conversation": {
      "id": "int",
      "title": "string",
      "user_id": "int",
      "created_at": "ISO date string",
      "updated_at": "ISO date string"
    }
  }
}
```

### Get User Conversations
- **GET** `/chat/conversations`
- **Description**: Retrieves all conversations for the authenticated user
- **Response**:
```json
{
  "success": true,
  "data": {
    "conversations": [
      {
        "id": "int",
        "title": "string",
        "user_id": "int",
        "created_at": "ISO date string",
        "updated_at": "ISO date string"
      }
    ]
  }
}
```

### Get Conversation Messages
- **GET** `/chat/conversation/{conversation_id}`
- **Description**: Retrieves all messages for a specific conversation
- **Response**:
```json
{
  "success": true,
  "data": {
    "messages": [
      {
        "id": "int",
        "conversation_id": "int",
        "role": "enum: user|assistant|tool",
        "content": "string",
        "timestamp": "ISO date string"
      }
    ]
  }
}
```

### Send Message to Conversation
- **POST** `/chat/conversation/{conversation_id}/message`
- **Description**: Sends a message to the conversation and gets AI response
- **Request Body**:
```json
{
  "role": "user",
  "content": "string"
}
```
- **Response**:
```json
{
  "success": true,
  "data": {
    "user_message": {
      "id": "int",
      "conversation_id": "int",
      "role": "user",
      "content": "string",
      "timestamp": "ISO date string"
    },
    "ai_response": {
      "id": "int",
      "conversation_id": "int",
      "role": "assistant",
      "content": "string",
      "timestamp": "ISO date string"
    },
    "tool_calls_executed": "int"
  }
}
```

### Delete Conversation
- **DELETE** `/chat/conversation/{conversation_id}`
- **Description**: Deletes a specific conversation
- **Response**:
```json
{
  "success": true,
  "data": {
    "message": "Conversation deleted successfully"
  }
}
```

### Update Conversation Title
- **PUT** `/chat/conversation/{conversation_id}/title`
- **Description**: Updates the title of a conversation
- **Request Body**:
```json
{
  "title": "string"
}
```
- **Response**:
```json
{
  "success": true,
  "data": {
    "conversation": {
      "id": "int",
      "title": "string",
      "user_id": "int",
      "created_at": "ISO date string",
      "updated_at": "ISO date string"
    }
  }
}
```

## Error Responses
All endpoints return error responses in the following format:
```json
{
  "success": false,
  "error": "Error message"
}
```

HTTP Status Codes:
- 200: Success
- 400: Bad Request (validation error)
- 401: Unauthorized (invalid/expired JWT)
- 403: Forbidden (trying to access another user's data)
- 404: Not Found (conversation/message doesn't exist)
- 500: Internal Server Error