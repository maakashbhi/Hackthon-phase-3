import axios from 'axios';
import { getAuthToken } from '@/utils/auth';

interface MessageData {
  role: 'user' | 'assistant' | 'tool';
  content: string;
}

interface ConversationData {
  title: string;
}

interface ApiResponse<T> {
  success: boolean;
  data?: T;
  error?: string;
}

class ChatService {
  private baseUrl: string;

  constructor() {
    this.baseUrl = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';
  }

  private getHeaders() {
    const token = getAuthToken();
    return {
      'Content-Type': 'application/json',
      ...(token && { Authorization: `Bearer ${token}` }),
    };
  }

  async getConversations(): Promise<ApiResponse<{ conversations: any[] }>> {
    try {
      const response = await axios.get(`${this.baseUrl}/chat/conversations`, {
        headers: this.getHeaders(),
      });
      return response.data;
    } catch (error: any) {
      console.error('Error fetching conversations:', error);
      return {
        success: false,
        error: error.response?.data?.detail || error.message || 'Failed to fetch conversations',
      };
    }
  }

  async getConversationMessages(conversationId: number): Promise<ApiResponse<{ messages: any[] }>> {
    try {
      const response = await axios.get(`${this.baseUrl}/chat/conversation/${conversationId}`, {
        headers: this.getHeaders(),
      });
      return response.data;
    } catch (error: any) {
      console.error('Error fetching conversation messages:', error);
      return {
        success: false,
        error: error.response?.data?.detail || error.message || 'Failed to fetch messages',
      };
    }
  }

  async createNewConversation(conversationData: ConversationData): Promise<ApiResponse<{ conversation: any }>> {
    try {
      const response = await axios.post(`${this.baseUrl}/chat/new`, conversationData, {
        headers: this.getHeaders(),
      });
      return response.data;
    } catch (error: any) {
      console.error('Error creating conversation:', error);
      return {
        success: false,
        error: error.response?.data?.detail || error.message || 'Failed to create conversation',
      };
    }
  }

  async sendMessage(conversationId: number, messageData: MessageData): Promise<ApiResponse<{ 
    user_message: any; 
    ai_response: any; 
    messages: any[];
    tool_calls_executed: number;
  }>> {
    try {
      const response = await axios.post(`${this.baseUrl}/chat/conversation/${conversationId}/message`, messageData, {
        headers: this.getHeaders(),
      });
      return response.data;
    } catch (error: any) {
      console.error('Error sending message:', error);
      return {
        success: false,
        error: error.response?.data?.detail || error.message || 'Failed to send message',
      };
    }
  }

  async deleteConversation(conversationId: number): Promise<ApiResponse<{ message: string }>> {
    try {
      const response = await axios.delete(`${this.baseUrl}/chat/conversation/${conversationId}`, {
        headers: this.getHeaders(),
      });
      return response.data;
    } catch (error: any) {
      console.error('Error deleting conversation:', error);
      return {
        success: false,
        error: error.response?.data?.detail || error.message || 'Failed to delete conversation',
      };
    }
  }

  async updateConversationTitle(conversationId: number, title: string): Promise<ApiResponse<{ conversation: any }>> {
    try {
      const response = await axios.put(
        `${this.baseUrl}/chat/conversation/${conversationId}/title`,
        { title },
        { headers: this.getHeaders() }
      );
      return response.data;
    } catch (error: any) {
      console.error('Error updating conversation title:', error);
      return {
        success: false,
        error: error.response?.data?.detail || error.message || 'Failed to update conversation title',
      };
    }
  }
}

export default new ChatService();