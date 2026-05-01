/**
 * Analysis Page
 * Full farm analysis workflow
 */

import React, { useState } from 'react';
import AnalysisForm from '../components/AnalysisForm';
import ResultsDisplay from '../components/ResultsDisplay';
import agriMindAPI from '../services/api';
import '../styles/pages.css';

const AnalysisPage = () => {
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleAnalysisSubmit = async (formData) => {
    setLoading(true);
    setError(null);
    setResults(null);

    try {
      const analysisData = {
        crop_type: formData.cropType,
        location: formData.location,
        nitrogen: parseFloat(formData.soilNitrogen) || 0,
        phosphorus: parseFloat(formData.soilPhosphorus) || 0,
        potassium: parseFloat(formData.soilPotassium) || 0,
        ph_level: parseFloat(formData.soilPh) || 7,
        soil_moisture: parseFloat(formData.soilMoisture) || 0,
        temperature: parseFloat(formData.temperature) || 0,
        rainfall: parseFloat(formData.rainfall) || 0,
        humidity: parseFloat(formData.humidity) || 0,
        wind_speed: parseFloat(formData.windSpeed) || 0,
        symptoms: formData.cropSymptoms
          ? formData.cropSymptoms.split(',').map((s) => s.trim())
          : [],
        field_stage: formData.fieldStage,
        affected_area: parseFloat(formData.affectedArea) || 0,
        language: 'en',
      };

      const response = await agriMindAPI.fullAnalysis(analysisData);
      setResults(response);
    } catch (err) {
      setError('Failed to perform analysis. Please try again.');
      console.error('Analysis error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="page-container analysis-page">
      <div className="page-header">
        <h1>Farm Analysis</h1>
        <p>Get comprehensive recommendations for your farm</p>
      </div>

      <div className="page-content">
        <div className="form-section">
          <AnalysisForm onSubmit={handleAnalysisSubmit} loading={loading} />
        </div>

        {error && <div className="error-message">{error}</div>}

        {results && <ResultsDisplay results={results} loading={loading} />}
      </div>
    </div>
  );
};

export default AnalysisPage;
