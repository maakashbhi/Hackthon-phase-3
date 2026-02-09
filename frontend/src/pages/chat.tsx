import React from 'react';
import ChatInterface from '@/components/chat/ChatInterface';
import { withAuth } from '@/hoc/withAuth';

const ChatPage: React.FC = () => {
  return (
    <div className="h-screen flex flex-col">
      <ChatInterface />
    </div>
  );
};

export default withAuth(ChatPage);