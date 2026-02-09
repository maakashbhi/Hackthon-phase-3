import React, { useState, useEffect, useRef } from 'react';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { ScrollArea } from '@/components/ui/scroll-area';
import { Badge } from '@/components/ui/badge';
import { Separator } from '@/components/ui/separator';
import { Avatar, AvatarFallback, AvatarImage } from '@/components/ui/avatar';
import { Bot, User as UserIcon, Send, Menu, X } from 'lucide-react';
import ChatService from '@/services/chatService';
import { useAuth } from '@/hooks/useAuth';

interface Message {
  id: number;
  role: 'user' | 'assistant' | 'tool';
  content: string;
  timestamp: string;
}

interface Conversation {
  id: number;
  title: string;
  created_at: string;
  updated_at: string;
}

const ChatInterface: React.FC = () => {
  const [inputValue, setInputValue] = useState<string>('');
  const [messages, setMessages] = useState<Message[]>([]);
  const [conversations, setConversations] = useState<Conversation[]>([]);
  const [activeConversationId, setActiveConversationId] = useState<number | null>(null);
  const [isLoading, setIsLoading] = useState<boolean>(false);
  const [sidebarOpen, setSidebarOpen] = useState<boolean>(true);
  const scrollAreaRef = useRef<HTMLDivElement>(null);
  const { user } = useAuth();

  // Load conversations when component mounts
  useEffect(() => {
    loadConversations();
  }, []);

  // Load messages when active conversation changes
  useEffect(() => {
    if (activeConversationId) {
      loadMessages(activeConversationId);
    } else {
      setMessages([]);
    }
  }, [activeConversationId]);

  // Scroll to bottom when messages change
  useEffect(() => {
    if (scrollAreaRef.current) {
      scrollAreaRef.current.scrollTop = scrollAreaRef.current.scrollHeight;
    }
  }, [messages]);

  const loadConversations = async () => {
    try {
      const response = await ChatService.getConversations();
      if (response.success && response.data) {
        setConversations(response.data.conversations);
        
        // If no active conversation and there are conversations, set the first one as active
        if (!activeConversationId && response.data.conversations.length > 0) {
          setActiveConversationId(response.data.conversations[0].id);
        }
      }
    } catch (error) {
      console.error('Error loading conversations:', error);
    }
  };

  const loadMessages = async (conversationId: number) => {
    try {
      setIsLoading(true);
      const response = await ChatService.getConversationMessages(conversationId);
      if (response.success && response.data) {
        setMessages(response.data.messages);
      }
    } catch (error) {
      console.error('Error loading messages:', error);
    } finally {
      setIsLoading(false);
    }
  };

  const createNewConversation = async () => {
    try {
      setIsLoading(true);
      
      // Create a temporary conversation with a default title
      const newConversation = {
        title: `New Chat ${new Date().toLocaleString()}`
      };
      
      const response = await ChatService.createNewConversation(newConversation);
      if (response.success && response.data) {
        const conversation = response.data.conversation;
        setConversations([conversation, ...conversations]);
        setActiveConversationId(conversation.id);
        setMessages([]);
      }
    } catch (error) {
      console.error('Error creating new conversation:', error);
    } finally {
      setIsLoading(false);
    }
  };

  const handleSendMessage = async () => {
    if (!inputValue.trim() || !activeConversationId || isLoading) return;

    try {
      setIsLoading(true);

      // Add user message to the UI immediately
      const userMessage: Message = {
        id: Date.now(), // Temporary ID
        role: 'user',
        content: inputValue,
        timestamp: new Date().toISOString()
      };

      setMessages(prev => [...prev, userMessage]);
      const messageToSend = inputValue;
      setInputValue('');

      // Send the message to the backend
      const response = await ChatService.sendMessage(activeConversationId, {
        role: 'user',
        content: messageToSend
      });

      if (response.success && response.data) {
        // Update with the actual messages from the backend
        setMessages(response.data.messages || []);
      }
    } catch (error) {
      console.error('Error sending message:', error);
      
      // Add error message to the UI
      setMessages(prev => [
        ...prev, 
        {
          id: Date.now(),
          role: 'assistant',
          content: 'Sorry, I encountered an error processing your request. Please try again.',
          timestamp: new Date().toISOString()
        }
      ]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyDown = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  const formatTime = (timestamp: string) => {
    return new Date(timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  };

  return (
    <div className="flex h-full w-full bg-background">
      {/* Sidebar for conversations */}
      {sidebarOpen && (
        <div className="w-64 bg-muted border-r flex flex-col">
          <div className="p-4">
            <Button 
              onClick={createNewConversation} 
              disabled={isLoading}
              className="w-full"
            >
              + New Chat
            </Button>
          </div>
          
          <Separator />
          
          <div className="flex-1 overflow-y-auto">
            <div className="p-2">
              {conversations.map((conv) => (
                <div
                  key={conv.id}
                  className={`p-3 rounded-lg mb-2 cursor-pointer hover:bg-accent transition-colors ${
                    activeConversationId === conv.id ? 'bg-accent' : ''
                  }`}
                  onClick={() => setActiveConversationId(conv.id)}
                >
                  <div className="font-medium truncate">{conv.title}</div>
                  <div className="text-xs text-muted-foreground">
                    {new Date(conv.updated_at).toLocaleDateString()}
                  </div>
                </div>
              ))}
              
              {conversations.length === 0 && (
                <div className="p-4 text-center text-muted-foreground">
                  No conversations yet
                </div>
              )}
            </div>
          </div>
        </div>
      )}

      {/* Main chat area */}
      <div className="flex-1 flex flex-col">
        {/* Header */}
        <div className="border-b p-4 flex items-center justify-between">
          <div className="flex items-center">
            {!sidebarOpen && (
              <Button 
                variant="ghost" 
                size="icon" 
                onClick={() => setSidebarOpen(true)}
                className="mr-2"
              >
                <Menu className="h-5 w-5" />
              </Button>
            )}
            <h2 className="text-xl font-bold">AI Todo Assistant</h2>
          </div>
          <div className="flex items-center space-x-2">
            <Badge variant="secondary">
              {user?.email || 'User'}
            </Badge>
          </div>
        </div>

        {/* Messages area */}
        <ScrollArea className="flex-1 p-4" ref={scrollAreaRef}>
          <div className="max-w-3xl mx-auto w-full space-y-6">
            {messages.length === 0 && !isLoading && (
              <div className="flex flex-col items-center justify-center h-full text-center py-12">
                <Bot className="h-12 w-12 text-muted-foreground mb-4" />
                <h3 className="text-xl font-semibold mb-2">Welcome to AI Todo Assistant</h3>
                <p className="text-muted-foreground max-w-md">
                  I can help you manage your todos using natural language. Try saying things like:
                </p>
                <ul className="mt-4 space-y-2 text-left max-w-md">
                  <li className="flex items-start">
                    <span className="text-primary mr-2">•</span>
                    <span>"Add a task to buy groceries"</span>
                  </li>
                  <li className="flex items-start">
                    <span className="text-primary mr-2">•</span>
                    <span>"Show me my pending tasks"</span>
                  </li>
                  <li className="flex items-start">
                    <span className="text-primary mr-2">•</span>
                    <span>"Mark task 3 as completed"</span>
                  </li>
                </ul>
              </div>
            )}

            {messages.map((message) => (
              <div 
                key={message.id} 
                className={`flex ${message.role === 'user' ? 'justify-end' : 'justify-start'}`}
              >
                <div 
                  className={`max-w-[80%] rounded-lg p-4 ${
                    message.role === 'user' 
                      ? 'bg-primary text-primary-foreground' 
                      : message.role === 'tool'
                        ? 'bg-secondary'
                        : 'bg-muted'
                  }`}
                >
                  <div className="flex items-start space-x-3">
                    {message.role !== 'user' && (
                      <Avatar className="w-8 h-8 bg-primary">
                        <AvatarFallback className="bg-primary text-primary-foreground">
                          {message.role === 'assistant' ? <Bot className="w-4 h-4" /> : <Bot className="w-4 h-4" />}
                        </AvatarFallback>
                      </Avatar>
                    )}
                    
                    <div className="flex-1">
                      <div className="font-medium mb-1">
                        {message.role === 'user' ? 'You' : 'AI Assistant'}
                      </div>
                      <div className="whitespace-pre-wrap">{message.content}</div>
                    </div>
                    
                    {message.role === 'user' && (
                      <Avatar className="w-8 h-8 bg-primary">
                        <AvatarFallback className="bg-primary text-primary-foreground">
                          <UserIcon className="w-4 h-4" />
                        </AvatarFallback>
                      </Avatar>
                    )}
                  </div>
                  
                  <div className="text-xs opacity-70 mt-2 text-right">
                    {formatTime(message.timestamp)}
                  </div>
                </div>
              </div>
            ))}

            {isLoading && messages.length > 0 && (
              <div className="flex justify-start">
                <div className="max-w-[80%] rounded-lg p-4 bg-muted">
                  <div className="flex items-center space-x-3">
                    <Avatar className="w-8 h-8 bg-primary">
                      <AvatarFallback className="bg-primary text-primary-foreground">
                        <Bot className="w-4 h-4" />
                      </AvatarFallback>
                    </Avatar>
                    <div className="flex-1">
                      <div className="font-medium mb-1">AI Assistant</div>
                      <div className="flex space-x-2">
                        <div className="w-2 h-2 rounded-full bg-muted-foreground animate-bounce"></div>
                        <div className="w-2 h-2 rounded-full bg-muted-foreground animate-bounce delay-100"></div>
                        <div className="w-2 h-2 rounded-full bg-muted-foreground animate-bounce delay-200"></div>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            )}
          </div>
        </ScrollArea>

        {/* Input area */}
        <div className="border-t p-4">
          <div className="max-w-3xl mx-auto flex space-x-2">
            <Input
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="Type a message to your AI assistant..."
              disabled={isLoading || !activeConversationId}
              className="flex-1"
            />
            <Button 
              onClick={handleSendMessage} 
              disabled={!inputValue.trim() || !activeConversationId || isLoading}
            >
              <Send className="h-4 w-4" />
            </Button>
          </div>
          <div className="text-xs text-center text-muted-foreground mt-2">
            AI Assistant can help you manage your todos using natural language
          </div>
        </div>
      </div>
    </div>
  );
};

export default ChatInterface;