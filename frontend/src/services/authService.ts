import apiClient from '@/utils/apiClient';

interface LoginCredentials {
  email: string;
  password: string;
}

interface RegisterData {
  email: string;
  password: string;
}

class AuthService {
  // Login user and store token
  static async login(credentials: LoginCredentials): Promise<{ success: boolean; data?: any; error?: string }> {
    try {
      const response = await apiClient.post('/auth/login', credentials);
      return response.data;
    } catch (error: any) {
      return {
        success: false,
        error: error.response?.data?.error || 'Login failed',
      };
    }
  }

  // Register a new user
  static async register(userData: RegisterData): Promise<{ success: boolean; data?: any; error?: string }> {
    try {
      const response = await apiClient.post('/auth/signup', userData);
      return response.data;
    } catch (error: any) {
      return {
        success: false,
        error: error.response?.data?.error || 'Registration failed',
      };
    }
  }

  // Logout user and clear token
  static async logout(): Promise<{ success: boolean; data?: any; error?: string }> {
    try {
      const response = await apiClient.post('/auth/logout');
      return response.data;
    } catch (error: any) {
      return {
        success: false,
        error: error.response?.data?.error || 'Logout failed',
      };
    }
  }

  // Check if user is authenticated
  static async checkAuth(): Promise<{ success: boolean; data?: any; error?: string }> {
    try {
      // This would typically make a request to a protected endpoint
      // that verifies the token and returns user info
      const response = await apiClient.get('/auth/me');
      return response.data;
    } catch (error: any) {
      return {
        success: false,
        error: error.response?.data?.error || 'Authentication check failed',
      };
    }
  }
}

export default AuthService;