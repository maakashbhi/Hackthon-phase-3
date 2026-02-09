import os
from typing import Dict, Any, List
from openai import OpenAI
from ..models.todo import TodoCreate, TodoUpdate, PriorityEnum, StatusEnum
from ..models.conversation import Message
from datetime import datetime
from .mcp_tools import todo_tools


class TodoAgent:
    """
    AI Agent that handles natural language processing for todo operations.
    Uses OpenAI's API to interpret user commands and execute appropriate actions.
    """
    
    def __init__(self):
        # Initialize OpenAI client
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY environment variable is required")
        
        self.client = OpenAI(api_key=api_key)
        self.model = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
        
        # Define the system prompt for the agent
        self.system_prompt = """
        You are a helpful AI assistant that manages todos for users. 
        You can add, list, update, complete, and delete todos based on user requests.
        When a user asks to perform a todo operation, you should call the appropriate function.
        
        Available functions:
        1. add_todo: Add a new todo with title, description, priority, and due_date
        2. list_todos: List todos with optional filter (pending/completed/all)
        3. update_todo: Update an existing todo with id and fields to change
        4. complete_todo: Mark a todo as completed using its id
        5. delete_todo: Delete a todo using its id
        
        Always confirm actions with the user before making changes, especially for delete operations.
        If you're unsure about any details, ask the user for clarification.
        """
    
    def process_message(self, user_message: str, user_id: int, conversation_id: int) -> Dict[str, Any]:
        """
        Process a user message and return an appropriate response.
        This method will determine the intent and call appropriate tools.
        """
        try:
            # Create the messages list for the API call
            messages = [
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_message}
            ]
            
            # Call the OpenAI API with function calling
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                tools=self._get_tools(),
                tool_choice="auto"
            )
            
            # Extract the response
            response_message = response.choices[0].message
            
            # Check if the model wants to call a function
            tool_calls = response_message.tool_calls
            
            if tool_calls:
                # Process tool calls
                tool_results = []
                
                for tool_call in tool_calls:
                    function_name = tool_call.function.name
                    function_args = eval(tool_call.function.arguments)
                    
                    # Call the appropriate function based on the tool name
                    if function_name == "add_todo":
                        result = todo_tools.add_todo(user_id, **function_args)
                    elif function_name == "list_todos":
                        result = todo_tools.list_todos(user_id, **function_args)
                    elif function_name == "update_todo":
                        result = todo_tools.update_todo(user_id, **function_args)
                    elif function_name == "complete_todo":
                        result = todo_tools.complete_todo(user_id, **function_args)
                    elif function_name == "delete_todo":
                        result = todo_tools.delete_todo(user_id, **function_args)
                    else:
                        result = {"error": f"Unknown function: {function_name}"}
                    
                    tool_results.append({
                        "tool_call_id": tool_call.id,
                        "role": "tool",
                        "name": function_name,
                        "content": str(result)
                    })
                
                # Get the final response from the assistant considering tool results
                final_messages = messages + [response_message] + tool_results
                
                final_response = self.client.chat.completions.create(
                    model=self.model,
                    messages=final_messages
                )
                
                return {
                    "response": final_response.choices[0].message.content,
                    "tool_calls_executed": len(tool_calls),
                    "success": True
                }
            else:
                # No tool calls were made, return the assistant's response directly
                return {
                    "response": response_message.content,
                    "tool_calls_executed": 0,
                    "success": True
                }
                
        except Exception as e:
            return {
                "response": f"Sorry, I encountered an error processing your request: {str(e)}",
                "success": False
            }
    
    def _get_tools(self) -> List[Dict[str, Any]]:
        """
        Define the available tools/functions for the AI agent.
        """
        return [
            {
                "type": "function",
                "function": {
                    "name": "add_todo",
                    "description": "Add a new todo item",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "title": {"type": "string", "description": "The title of the todo"},
                            "description": {"type": "string", "description": "Optional description of the todo"},
                            "priority": {"type": "string", "enum": ["high", "medium", "low"], "description": "Priority level"},
                            "due_date": {"type": "string", "description": "Due date in YYYY-MM-DD format"}
                        },
                        "required": ["title"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "list_todos",
                    "description": "List todos with optional filter",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "filter": {"type": "string", "enum": ["pending", "completed", "all"], "description": "Filter for listing todos"}
                        }
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "update_todo",
                    "description": "Update an existing todo",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "id": {"type": "integer", "description": "ID of the todo to update"},
                            "title": {"type": "string", "description": "New title"},
                            "description": {"type": "string", "description": "New description"},
                            "priority": {"type": "string", "enum": ["high", "medium", "low"], "description": "New priority"},
                            "due_date": {"type": "string", "description": "New due date in YYYY-MM-DD format"},
                            "status": {"type": "string", "enum": ["pending", "completed"], "description": "New status"}
                        },
                        "required": ["id"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "complete_todo",
                    "description": "Mark a todo as completed",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "id": {"type": "integer", "description": "ID of the todo to mark as completed"}
                        },
                        "required": ["id"]
                    }
                }
            },
            {
                "type": "function",
                "function": {
                    "name": "delete_todo",
                    "description": "Delete a todo",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "id": {"type": "integer", "description": "ID of the todo to delete"}
                        },
                        "required": ["id"]
                    }
                }
            }
        ]


# Global instance of the agent
todo_agent = TodoAgent()