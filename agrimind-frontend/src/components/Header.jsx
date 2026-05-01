/**
 * Header Component
 * Navigation bar for the application
 */

import React from 'react';
import { Link } from 'react-router-dom';
import { FaLeaf } from 'react-icons/fa';
import '../styles/Header.css';

const Header = () => {
  return (
    <header className="header">
      <div className="header-container">
        <div className="header-brand">
          <FaLeaf className="header-logo" />
          <Link to="/" className="header-title">
            AgriMind
          </Link>
        </div>
        <nav className="header-nav">
          <Link to="/" className="nav-link">
            Home
          </Link>
          <Link to="/analysis" className="nav-link">
            Analysis
          </Link>
          <Link to="/chat" className="nav-link">
            Q&A
          </Link>
          <Link to="/quiz" className="nav-link">
            Quiz
          </Link>
        </nav>
      </div>
    </header>
  );
};

export default Header;
