/**
 * Analysis Form Component
 * Collects farm analysis parameters from user
 */

import React, { useState } from 'react';
import '../styles/components.css';

const AnalysisForm = ({ onSubmit, loading }) => {
  const [formData, setFormData] = useState({
    farmName: '',
    location: '',
    cropType: 'wheat',
    temperature: '',
    rainfall: '',
    humidity: '',
    windSpeed: '',
    soilNitrogen: '',
    soilPhosphorus: '',
    soilPotassium: '',
    soilPh: '',
    soilMoisture: '',
    cropSymptoms: '',
    fieldStage: 'vegetative',
    affectedArea: '',
  });

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit(formData);
  };

  return (
    <form className="analysis-form" onSubmit={handleSubmit}>
      <div className="form-section">
        <h3>Farm Information</h3>
        <div className="form-group">
          <label htmlFor="farmName">Farm Name</label>
          <input
            type="text"
            id="farmName"
            name="farmName"
            value={formData.farmName}
            onChange={handleChange}
            placeholder="e.g., Green Valley Farm"
            required
          />
        </div>
        <div className="form-group">
          <label htmlFor="location">Location</label>
          <input
            type="text"
            id="location"
            name="location"
            value={formData.location}
            onChange={handleChange}
            placeholder="e.g., Nashik, Maharashtra"
            required
          />
        </div>
        <div className="form-group">
          <label htmlFor="cropType">Crop Type</label>
          <select
            id="cropType"
            name="cropType"
            value={formData.cropType}
            onChange={handleChange}
          >
            <option value="wheat">Wheat</option>
            <option value="rice">Rice</option>
            <option value="corn">Corn</option>
            <option value="soybeans">Soybeans</option>
            <option value="tomato">Tomato</option>
            <option value="potato">Potato</option>
            <option value="cotton">Cotton</option>
            <option value="sugarcane">Sugarcane</option>
          </select>
        </div>
      </div>

      <div className="form-section">
        <h3>Weather Conditions</h3>
        <div className="form-row">
          <div className="form-group">
            <label htmlFor="temperature">Temperature (C)</label>
            <input
              type="number"
              id="temperature"
              name="temperature"
              value={formData.temperature}
              onChange={handleChange}
              placeholder="20"
              step="0.1"
            />
          </div>
          <div className="form-group">
            <label htmlFor="rainfall">Rainfall (mm)</label>
            <input
              type="number"
              id="rainfall"
              name="rainfall"
              value={formData.rainfall}
              onChange={handleChange}
              placeholder="0"
              step="0.1"
            />
          </div>
        </div>
        <div className="form-row">
          <div className="form-group">
            <label htmlFor="humidity">Humidity (%)</label>
            <input
              type="number"
              id="humidity"
              name="humidity"
              value={formData.humidity}
              onChange={handleChange}
              placeholder="60"
              min="0"
              max="100"
            />
          </div>
          <div className="form-group">
            <label htmlFor="windSpeed">Wind Speed (km/h)</label>
            <input
              type="number"
              id="windSpeed"
              name="windSpeed"
              value={formData.windSpeed}
              onChange={handleChange}
              placeholder="10"
              step="0.1"
            />
          </div>
        </div>
      </div>

      <div className="form-section">
        <h3>Soil Properties</h3>
        <div className="form-row">
          <div className="form-group">
            <label htmlFor="soilNitrogen">Nitrogen (0-100)</label>
            <input
              type="number"
              id="soilNitrogen"
              name="soilNitrogen"
              value={formData.soilNitrogen}
              onChange={handleChange}
              placeholder="50"
              min="0"
              max="100"
            />
          </div>
          <div className="form-group">
            <label htmlFor="soilPhosphorus">Phosphorus (0-100)</label>
            <input
              type="number"
              id="soilPhosphorus"
              name="soilPhosphorus"
              value={formData.soilPhosphorus}
              onChange={handleChange}
              placeholder="30"
              min="0"
              max="100"
            />
          </div>
          <div className="form-group">
            <label htmlFor="soilPotassium">Potassium (0-100)</label>
            <input
              type="number"
              id="soilPotassium"
              name="soilPotassium"
              value={formData.soilPotassium}
              onChange={handleChange}
              placeholder="70"
              min="0"
              max="100"
            />
          </div>
        </div>
        <div className="form-row">
          <div className="form-group">
            <label htmlFor="soilPh">Soil pH</label>
            <input
              type="number"
              id="soilPh"
              name="soilPh"
              value={formData.soilPh}
              onChange={handleChange}
              placeholder="7"
              min="3"
              max="10"
              step="0.1"
            />
          </div>
          <div className="form-group">
            <label htmlFor="soilMoisture">Soil Moisture (%)</label>
            <input
              type="number"
              id="soilMoisture"
              name="soilMoisture"
              value={formData.soilMoisture}
              onChange={handleChange}
              placeholder="35"
              min="0"
              max="100"
            />
          </div>
        </div>
      </div>

      <div className="form-section">
        <h3>Crop Health</h3>
        <div className="form-row">
          <div className="form-group">
            <label htmlFor="fieldStage">Growth Stage</label>
            <select
              id="fieldStage"
              name="fieldStage"
              value={formData.fieldStage}
              onChange={handleChange}
            >
              <option value="seedling">Seedling</option>
              <option value="vegetative">Vegetative</option>
              <option value="reproductive">Reproductive</option>
              <option value="maturity">Maturity</option>
            </select>
          </div>
          <div className="form-group">
            <label htmlFor="affectedArea">Affected Area (%)</label>
            <input
              type="number"
              id="affectedArea"
              name="affectedArea"
              value={formData.affectedArea}
              onChange={handleChange}
              placeholder="0"
              min="0"
              max="100"
            />
          </div>
        </div>
        <div className="form-group">
          <label htmlFor="cropSymptoms">Symptoms (comma-separated)</label>
          <textarea
            id="cropSymptoms"
            name="cropSymptoms"
            value={formData.cropSymptoms}
            onChange={handleChange}
            placeholder="e.g., yellow leaves, wilting, brown spots"
            rows="3"
          />
        </div>
      </div>

      <button type="submit" className="submit-btn" disabled={loading}>
        {loading ? 'Analyzing...' : 'Analyze Farm'}
      </button>
    </form>
  );
};

export default AnalysisForm;
