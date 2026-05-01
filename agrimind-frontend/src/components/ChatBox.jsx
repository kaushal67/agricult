/**
 * Chat Box Component
 * Q&A interface for agricultural queries
 */

import React, { useState, useRef, useEffect } from 'react';
import { FaLeaf, FaPaperPlane } from 'react-icons/fa';
import '../styles/components.css';

const ChatBox = ({ onSendMessage, loading }) => {
  const [messages, setMessages] = useState([
    {
      id: 1,
      text: 'Hello! I am AgriMind, your AI agriculture assistant. Ask me anything about farming, crop management, soil health, weather patterns, and more!',
      sender: 'bot',
      timestamp: new Date(),
    },
  ]);
  const [input, setInput] = useState('');
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = async (e) => {
    e.preventDefault();
    if (!input.trim() || loading) return;

    // Add user message
    const userMessage = {
      id: messages.length + 1,
      text: input,
      sender: 'user',
      timestamp: new Date(),
    };
    setMessages((prev) => [...prev, userMessage]);
    setInput('');

    // Get response from backend
    const response = await onSendMessage(input);

    const botMessage = {
      id: messages.length + 2,
      text:
        response?.response ||
        response?.answer ||
        response?.data?.response ||
        response?.data?.answer ||
        response?.message ||
        'Sorry, I could not get an answer from AgriMind.',
      sender: 'bot',
      timestamp: new Date(),
    };
    setMessages((prev) => [...prev, botMessage]);
  };

  return (
    <div className="chatbox-container">
      <div className="chatbox-header">
        <FaLeaf className="chatbox-icon" />
        <h2>Ask AgriMind</h2>
      </div>

      <div className="messages-container">
        {messages.map((message) => (
          <div key={message.id} className={`message message-${message.sender}`}>
            <div className="message-content">
              <p>{message.text}</p>
              <span className="message-time">
                {message.timestamp.toLocaleTimeString([], {
                  hour: '2-digit',
                  minute: '2-digit',
                })}
              </span>
            </div>
          </div>
        ))}
        {loading && (
          <div className="message message-bot loading">
            <div className="message-content">
              <div className="typing-dots">
                <span></span>
                <span></span>
                <span></span>
              </div>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      <form className="chat-input-form" onSubmit={handleSendMessage}>
        <input
          type="text"
          className="chat-input"
          placeholder="Ask about farming, crops, soil, weather..."
          value={input}
          onChange={(e) => setInput(e.target.value)}
          disabled={loading}
        />
        <button type="submit" className="chat-send-btn" disabled={loading || !input.trim()}>
          <FaPaperPlane />
        </button>
      </form>
    </div>
  );
};

export default ChatBox;
