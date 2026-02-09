import axios, { AxiosInstance, AxiosRequestConfig, AxiosResponse, AxiosError } from 'axios';

// Create an axios instance
const apiClient: AxiosInstance = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000',
  timeout: 10000, // 10 seconds timeout
});

// Request interceptor to add auth token to requests
apiClient.interceptors.request.use(
  (config: AxiosRequestConfig) => {
    // Get the token from wherever you're storing it (localStorage, cookies, etc.)
    // For this implementation, we'll assume the token is stored in a cookie named 'access_token'
    // In a real implementation, you might need to handle getting the token differently
    const token = getCookie('access_token');
    
    if (token) {
      if (!config.headers) {
        config.headers = {};
      }
      config.headers.Authorization = `Bearer ${token}`;
    }
    
    return config;
  },
  (error: AxiosError) => {
    return Promise.reject(error);
  }
);

// Response interceptor to handle common error cases
apiClient.interceptors.response.use(
  (response: AxiosResponse) => {
    return response;
  },
  (error: AxiosError) => {
    // Handle specific error cases
    if (error.response?.status === 401) {
      // Token might be expired or invalid, redirect to login
      window.location.href = '/login';
    }
    
    return Promise.reject(error);
  }
);

// Helper function to get cookie by name
function getCookie(name: string): string | undefined {
  if (typeof document === 'undefined') {
    return undefined; // Not running in browser environment
  }
  
  const value = `; ${document.cookie}`;
  const parts = value.split(`; ${name}=`);
  if (parts.length === 2) return parts.pop()?.split(';').shift();
}

export default apiClient;