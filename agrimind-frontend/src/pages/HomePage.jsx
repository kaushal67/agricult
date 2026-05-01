/**
 * Home Page
 * Landing page for AgriMind
 */

import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { FaLeaf, FaCloud, FaHeartbeat, FaRobot, FaQuestionCircle } from 'react-icons/fa';
import agriMindAPI from '../services/api';
import '../styles/pages.css';

const HomePage = () => {
  const [stats, setStats] = useState(null);
  const [systemStatus, setSystemStatus] = useState('checking');

 useEffect(() => {
  const fetchData = async () => {
    try {
      const response = await agriMindAPI.healthCheck();

      if (response.status === 'ok' || response.status === 'healthy') {
        setSystemStatus('online');
      } else {
        setSystemStatus('offline');
      }

      const statsResponse = await agriMindAPI.stats();

      if (statsResponse.status === 'success') {
        setStats(statsResponse);
      } else {
        console.error('Failed to fetch stats:', statsResponse);
      }

    } catch (error) {
      console.error('API Error:', error);
      setSystemStatus('offline');
    }
  };

  fetchData();
}, []);
  return (
    <div className="page-container home-page">
      <section className="hero-section">
        <div className="hero-content">
          <FaLeaf className="hero-icon" />
          <h1>Welcome to AgriMind</h1>
          <p>AI-Powered Agriculture Intelligence System</p>
          <p className="hero-subtitle">
            Get intelligent recommendations for weather, soil health, crop management, and farming decisions
          </p>
          <div className="hero-buttons">
            <Link to="/analysis" className="btn btn-primary">
              Start Analysis
            </Link>
            <Link to="/chat" className="btn btn-secondary">
              Ask Questions
            </Link>
          </div>
        </div>
      </section>

      <section className="features-section">
        <h2>Key Features</h2>
        <div className="features-grid">
          <Link to="/analysis" className="feature-card">
            <FaCloud className="feature-icon" />
            <h3>Weather Analysis</h3>
            <p>AI-powered weather analysis with irrigation and planting recommendations</p>
          </Link>
          <Link to="/analysis" className="feature-card">
            <FaLeaf className="feature-icon" />
            <h3>Soil Health</h3>
            <p>NPK analysis, pH levels, and fertilizer recommendations</p>
          </Link>
          <Link to="/analysis" className="feature-card">
            <FaHeartbeat className="feature-icon" />
            <h3>Crop Health</h3>
            <p>Disease detection and treatment recommendations</p>
          </Link>
          <Link to="/chat" className="feature-card">
            <FaRobot className="feature-icon" />
            <h3>AI Q&A</h3>
            <p>Ask agricultural questions and get expert answers</p>
          </Link>
          <Link to="/quiz" className="feature-card">
            <FaQuestionCircle className="feature-icon" />
            <h3>Farmer Quiz</h3>
            <p>Practice soil, weather, irrigation, and crop health topics</p>
          </Link>
        </div>
      </section>

      <section className="system-status-section">
        <h2>System Status</h2>
        <div className="status-card">
          <div className={`status-indicator status-${systemStatus}`}></div>
          <p>
            Backend Status: <strong>{systemStatus.toUpperCase()}</strong>
          </p>
          {stats && (
            <div className="stats-info">
              <p>Documents in Knowledge Base: {stats.vector_store?.total_documents ?? 'Loading...'}</p>
              <p>API Version: {stats.system?.api_version || 'N/A'}</p>
            </div>
          )}
        </div>
      </section>

      <section className="info-section">
        <h2>How It Works</h2>
        <div className="steps">
          <div className="step">
            <div className="step-number">1</div>
            <h3>Provide Information</h3>
            <p>Enter your farm details, weather conditions, soil properties, and crop health</p>
          </div>
          <div className="step">
            <div className="step-number">2</div>
            <h3>AI Analysis</h3>
            <p>Our 6 specialized AI agents analyze your data</p>
          </div>
          <div className="step">
            <div className="step-number">3</div>
            <h3>Get Recommendations</h3>
            <p>Receive actionable recommendations for your farm</p>
          </div>
          <div className="step">
            <div className="step-number">4</div>
            <h3>Implement & Monitor</h3>
            <p>Follow the recommendations and monitor your results</p>
          </div>
        </div>
      </section>

      <section className="cta-section">
        <h2>Ready to Optimize Your Farm?</h2>
        <p>Start with a comprehensive analysis or ask our AI assistant</p>
        <div className="cta-buttons">
          <Link to="/analysis" className="btn btn-large btn-primary">
            Analyze Your Farm
          </Link>
          <Link to="/chat" className="btn btn-large btn-secondary">
            Chat with AgriMind
          </Link>
        </div>
      </section>
    </div>
  );
};

export default HomePage;
