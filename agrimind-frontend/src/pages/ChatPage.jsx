/**
 * Chat Page
 * Q&A interface for agricultural queries
 */

import React, { useState } from 'react';
import ChatBox from '../components/ChatBox';
import agriMindAPI from '../services/api';
import '../styles/pages.css';

const ChatPage = () => {
  const [loading, setLoading] = useState(false);

  const handleSendMessage = async (message) => {
    setLoading(true);
    try {
      const response = await agriMindAPI.chat({
        query: message,
      });
      setLoading(false);
      return response;
    } catch (error) {
      setLoading(false);
      console.error('Chat error:', error);
      return {
        status: 'error',
        message: 'Failed to get response',
      };
    }
  };

  return (
    <div className="page-container chat-page">
      <div className="page-header">
        <h1>AgriMind Q&A</h1>
        <p>Ask questions about agriculture, farming, and crop management</p>
      </div>

      <div className="page-content">
        <ChatBox onSendMessage={handleSendMessage} loading={loading} />
      </div>
    </div>
  );
};

export default ChatPage;
