import apiClient from '@/utils/apiClient';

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

interface CreateTodoData {
  title: string;
  description?: string;
  priority?: 'high' | 'medium' | 'low';
  due_date?: string; // ISO string
  status?: 'pending' | 'completed';
}

interface UpdateTodoData {
  title?: string;
  description?: string;
  priority?: 'high' | 'medium' | 'low';
  due_date?: string; // ISO string
  status?: 'pending' | 'completed';
}

class TodoService {
  // Get all todos for the current user
  static async getTodos(): Promise<{ success: boolean; data?: { todos: Todo[] }; error?: string }> {
    try {
      const response = await apiClient.get('/todos');
      return response.data;
    } catch (error: any) {
      return {
        success: false,
        error: error.response?.data?.error || 'Failed to fetch todos',
      };
    }
  }

  // Create a new todo
  static async createTodo(todoData: CreateTodoData): Promise<{ success: boolean; data?: { todo: Todo }; error?: string }> {
    try {
      const response = await apiClient.post('/todos', todoData);
      return response.data;
    } catch (error: any) {
      return {
        success: false,
        error: error.response?.data?.error || 'Failed to create todo',
      };
    }
  }

  // Get a specific todo by ID
  static async getTodoById(id: number): Promise<{ success: boolean; data?: { todo: Todo }; error?: string }> {
    try {
      const response = await apiClient.get(`/todos/${id}`);
      return response.data;
    } catch (error: any) {
      return {
        success: false,
        error: error.response?.data?.error || 'Failed to fetch todo',
      };
    }
  }

  // Update a specific todo by ID
  static async updateTodo(id: number, todoData: UpdateTodoData): Promise<{ success: boolean; data?: { todo: Todo }; error?: string }> {
    try {
      const response = await apiClient.put(`/todos/${id}`, todoData);
      return response.data;
    } catch (error: any) {
      return {
        success: false,
        error: error.response?.data?.error || 'Failed to update todo',
      };
    }
  }

  // Delete a specific todo by ID
  static async deleteTodo(id: number): Promise<{ success: boolean; data?: { message: string }; error?: string }> {
    try {
      const response = await apiClient.delete(`/todos/${id}`);
      return response.data;
    } catch (error: any) {
      return {
        success: false,
        error: error.response?.data?.error || 'Failed to delete todo',
      };
    }
  }
}

export default TodoService;