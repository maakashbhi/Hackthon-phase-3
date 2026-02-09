import React, { useState, useEffect } from 'react';
import TodoService from '@/services/todoService';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Checkbox } from '@/components/ui/checkbox';

interface Todo {
  id: number;
  title: string;
  description?: string;
  priority: 'high' | 'medium' | 'low';
  due_date?: string; // ISO string
  status: 'pending' | 'completed';
  user_id: number;
  created_at: string; // ISO string
  updated_at: string; // ISO string
}

interface TodoListProps {
  userId: number;
}

const TodoList: React.FC<TodoListProps> = ({ userId }) => {
  const [todos, setTodos] = useState<Todo[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchTodos();
  }, [userId]);

  const fetchTodos = async () => {
    try {
      setLoading(true);
      const response = await TodoService.getTodos();
      
      if (response.success && response.data) {
        setTodos(response.data.todos);
      } else {
        setError(response.error || 'Failed to fetch todos');
      }
    } catch (err) {
      setError('An unexpected error occurred');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleToggleComplete = async (id: number, currentStatus: string) => {
    try {
      const newStatus = currentStatus === 'completed' ? 'pending' : 'completed';
      const response = await TodoService.updateTodo(id, { status: newStatus as 'pending' | 'completed' });
      
      if (response.success && response.data) {
        setTodos(todos.map(todo => 
          todo.id === id ? { ...todo, status: response.data!.todo.status } : todo
        ));
      } else {
        setError(response.error || 'Failed to update todo');
      }
    } catch (err) {
      setError('An unexpected error occurred while updating todo');
      console.error(err);
    }
  };

  const handleDelete = async (id: number) => {
    try {
      const response = await TodoService.deleteTodo(id);
      
      if (response.success) {
        setTodos(todos.filter(todo => todo.id !== id));
      } else {
        setError(response.error || 'Failed to delete todo');
      }
    } catch (err) {
      setError('An unexpected error occurred while deleting todo');
      console.error(err);
    }
  };

  if (loading) {
    return <div>Loading todos...</div>;
  }

  if (error) {
    return <div className="text-red-500">Error: {error}</div>;
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle>Your Todos</CardTitle>
      </CardHeader>
      <CardContent>
        {todos.length === 0 ? (
          <p>No todos yet. Add your first todo!</p>
        ) : (
          <ul className="space-y-4">
            {todos.map(todo => (
              <li key={todo.id} className="border rounded-lg p-4 flex items-start">
                <div className="flex items-center mr-4">
                  <Checkbox
                    checked={todo.status === 'completed'}
                    onCheckedChange={() => handleToggleComplete(todo.id, todo.status)}
                    aria-label={`Mark todo "${todo.title}" as ${todo.status === 'completed' ? 'incomplete' : 'complete'}`}
                  />
                </div>
                
                <div className="flex-1">
                  <div className="flex justify-between items-start">
                    <h3 className={`${todo.status === 'completed' ? 'line-through text-gray-500' : ''}`}>
                      {todo.title}
                    </h3>
                    
                    <span className={`ml-2 px-2 py-1 rounded-full text-xs ${
                      todo.priority === 'high' ? 'bg-red-100 text-red-800' :
                      todo.priority === 'medium' ? 'bg-yellow-100 text-yellow-800' :
                      'bg-green-100 text-green-800'
                    }`}>
                      {todo.priority}
                    </span>
                  </div>
                  
                  {todo.description && (
                    <p className="text-gray-600 mt-1">{todo.description}</p>
                  )}
                  
                  {todo.due_date && (
                    <p className={`text-xs mt-2 ${
                      new Date(todo.due_date) < new Date() && todo.status !== 'completed' 
                        ? 'text-red-500' 
                        : 'text-gray-500'
                    }`}>
                      Due: {new Date(todo.due_date).toLocaleDateString()}
                    </p>
                  )}
                </div>
                
                <div className="ml-4 flex space-x-2">
                  <Button 
                    variant="outline" 
                    size="sm"
                    onClick={() => handleDelete(todo.id)}
                  >
                    Delete
                  </Button>
                </div>
              </li>
            ))}
          </ul>
        )}
      </CardContent>
    </Card>
  );
};

export default TodoList;