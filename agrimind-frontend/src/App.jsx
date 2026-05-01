/**
 * Main App Component
 * Application root with routing
 */

import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Header from './components/Header';
import HomePage from './pages/HomePage';
import AnalysisPage from './pages/AnalysisPage';
import ChatPage from './pages/ChatPage';
import QuizPage from './pages/QuizPage';
import './App.css';

function App() {
  return (
    <Router>
      <div className="app">
        <Header />
        <main className="main-content">
          <Routes>
            <Route path="/" element={<HomePage />} />
            <Route path="/analysis" element={<AnalysisPage />} />
            <Route path="/chat" element={<ChatPage />} />
            <Route path="/quiz" element={<QuizPage />} />
          </Routes>
        </main>
        <footer className="footer">
          <p>&copy; 2024 AgriMind - AI-Powered Agriculture System. All rights reserved.</p>
        </footer>
      </div>
    </Router>
  );
}

export default App;
