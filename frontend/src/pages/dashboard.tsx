import React from 'react';
import TodoList from '../components/todo/TodoList';
import { Button } from '@/components/ui/button';
import Link from 'next/link';

const DashboardPage: React.FC = () => {
  // Mock user ID - in a real app, this would come from the auth context
  const userId = 1;

  return (
    <div className="container mx-auto py-8">
      <div className="flex justify-between items-center mb-8">
        <h1 className="text-3xl font-bold">Todo Dashboard</h1>
        <div className="flex space-x-4">
          <Link href="/chat">
            <Button variant="outline">AI Chat Assistant</Button>
          </Link>
          <Button variant="outline">Add Todo</Button>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="md:col-span-2">
          <TodoList userId={userId} />
        </div>

        <div className="space-y-6">
          <div className="bg-white p-6 rounded-lg shadow">
            <h2 className="text-xl font-semibold mb-4">Quick Stats</h2>
            <div className="space-y-2">
              <div className="flex justify-between">
                <span>Total Todos:</span>
                <span className="font-medium">12</span>
              </div>
              <div className="flex justify-between">
                <span>Completed:</span>
                <span className="font-medium">5</span>
              </div>
              <div className="flex justify-between">
                <span>Overdue:</span>
                <span className="font-medium text-red-500">2</span>
              </div>
            </div>
          </div>

          <div className="bg-white p-6 rounded-lg shadow">
            <h2 className="text-xl font-semibold mb-4">Upcoming</h2>
            <div className="space-y-3">
              <div className="p-3 border-l-4 border-blue-500 bg-gray-50">
                <p className="font-medium">Meeting with team</p>
                <p className="text-sm text-gray-500">Tomorrow, 10:00 AM</p>
              </div>
              <div className="p-3 border-l-4 border-yellow-500 bg-gray-50">
                <p className="font-medium">Project deadline</p>
                <p className="text-sm text-gray-500">In 3 days</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default DashboardPage;