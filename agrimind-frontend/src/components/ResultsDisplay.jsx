/**
 * Results Display Component
 * Shows analysis results from the backend
 */

import React from 'react';
import { FaCheck, FaExclamationTriangle, FaLeaf } from 'react-icons/fa';
import '../styles/components.css';

const ResultsDisplay = ({ results, loading }) => {
  if (loading) {
    return <div className="results-loading">Loading analysis results...</div>;
  }

  if (!results) {
    return null;
  }

  if (results.status === 'error') {
    return (
      <div className="results-error">
        <FaExclamationTriangle className="error-icon" />
        <h3>Error</h3>
        <p>{results.message}</p>
      </div>
    );
  }

  const displayText = (value, fallback = 'N/A') => {
    if (value === null || value === undefined || value === '') return fallback;
    if (typeof value === 'string' || typeof value === 'number') return value;
    if (Array.isArray(value)) return value.map((item) => displayText(item)).join(', ');
    return JSON.stringify(value);
  };

  const data = results.data || results;

  const renderAgentAnalysis = (agent) => (
    <div className="analysis-details">
      <p>{displayText(agent.analysis)}</p>
      <div className="detail-item">
        <span className="label">Confidence:</span>
        <span className="value">
          {agent.confidence !== undefined ? `${Math.round(agent.confidence * 100)}%` : 'N/A'}
        </span>
      </div>
    </div>
  );

  const renderSection = (title, content, icon) => (
    <div className="result-section">
      <h3 className="section-title">
        {icon}
        {title}
      </h3>
      <div className="section-content">{content}</div>
    </div>
  );

  return (
    <div className="results-container">
      <div className="results-header">
        <FaLeaf className="results-icon" />
        <h2>Analysis Results</h2>
      </div>

      {/* Overall Recommendation */}
      {data.overall_assessment && (
        renderSection(
          'Overall Recommendation',
          <p className="recommendation">{displayText(data.overall_assessment)}</p>,
          <FaCheck className="section-icon" />
        )
      )}

      {/* Weather Analysis */}
      {data.weather_analysis && (
        renderSection(
          'Weather Analysis',
          renderAgentAnalysis(data.weather_analysis),
          <FaLeaf className="section-icon" />
        )
      )}

      {/* Soil Analysis */}
      {data.soil_analysis && (
        renderSection(
          'Soil Analysis',
          renderAgentAnalysis(data.soil_analysis),
          <FaLeaf className="section-icon" />
        )
      )}

      {/* Crop Health */}
      {data.crop_health_analysis && (
        renderSection(
          'Crop Health',
          renderAgentAnalysis(data.crop_health_analysis),
          <FaLeaf className="section-icon" />
        )
      )}

      {/* Action Plan */}
      {data.recommendations?.length > 0 && (
        <div className="result-section">
          <h3 className="section-title">
            <FaCheck className="section-icon" />
            Action Plan
          </h3>
          <div className="action-plan">
            {data.recommendations.map((item, index) => (
              <div key={index} className="action-item">
                <span className="action-number">{index + 1}</span>
                <span className="action-text">
                  {displayText(item.action)}
                  {item.priority && ` (${item.priority} priority)`}
                </span>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Raw Response for debugging */}
      {data.knowledge_context && (
        <div className="result-section details">
          <h3 className="section-title">Knowledge Context</h3>
          <p className="explanation">{displayText(data.knowledge_context)}</p>
        </div>
      )}
    </div>
  );
};

export default ResultsDisplay;
