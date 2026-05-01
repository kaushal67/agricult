/**
 * API Service for AgriMind Backend
 * Handles all communication with the FastAPI backend
 */

import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://127.0.0.1:8001';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

const formatApiDetail = (detail) => {
  if (Array.isArray(detail)) {
    return detail
      .map((item) => {
        if (typeof item === 'string') return item;
        const field = Array.isArray(item.loc) ? item.loc.join('.') : item.loc;
        return `${field || 'Field'}: ${item.msg || 'Invalid value'}`;
      })
      .join('\n');
  }

  if (detail && typeof detail === 'object') {
    return detail.message || JSON.stringify(detail);
  }

  return detail || 'API Error';
};

// Error handler
const handleError = (error) => {
  if (error.response) {
    return {
      status: 'error',
      message: formatApiDetail(error.response.data?.detail),
      data: error.response.data,
    };
  }
  return {
    status: 'error',
    message: 'Network error. Make sure the backend is running.',
    data: null,
  };
};

export const agriMindAPI = {
  // Health check
  async healthCheck() {
    try {
      const response = await api.get('/health');
      return response.data;
    } catch (error) {
      return handleError(error);
    }
  },

  // Full farm analysis
  async fullAnalysis(data) {
    try {
      const response = await api.post('/analyze', data);
      return response.data;
    } catch (error) {
      return handleError(error);
    }
  },

  // Soil analysis
  async soilAnalysis(data) {
    try {
      const response = await api.post('/soil-analysis', data);
      return response.data;
    } catch (error) {
      return handleError(error);
    }
  },

  // Weather analysis
  async weatherAnalysis(data) {
    try {
      const response = await api.post('/weather-analysis', data);
      return response.data;
    } catch (error) {
      return handleError(error);
    }
  },

  // Crop health analysis
  async cropHealthAnalysis(data) {
    try {
      const response = await api.post('/crop-health', data);
      return response.data;
    } catch (error) {
      return handleError(error);
    }
  },

  // Chat/Q&A
  async chat(data) {
    try {
      const response = await api.post('/chat', data);
      return response.data;
    } catch (error) {
      return handleError(error);
    }
  },

  // Learning quizzes
  async generateQuiz(topic, count = 5) {
    try {
      const response = await api.post('/quiz/generate', { topic, count });
      return response.data;
    } catch (error) {
      return handleError(error);
    }
  },

  async checkQuiz(questions, answers) {
    try {
      const response = await api.post('/quiz/check', { questions, answers });
      return response.data;
    } catch (error) {
      return handleError(error);
    }
  },

  // Knowledge search
  async searchKnowledge(query, cropType, numResults = 5) {
    try {
      const response = await api.get('/search-knowledge', {
        params: {
          query,
          crop_type: cropType,
          num_results: numResults,
        },
      });
      return response.data;
    } catch (error) {
      return handleError(error);
    }
  },

  // Vector store status
  async vectorStoreStatus() {
    try {
      const response = await api.get('/vector-store-status');
      return response.data;
    } catch (error) {
      return handleError(error);
    }
  },

  // Stats
  async stats() {
    try {
      const response = await api.get('/stats');
      return response.data;
    } catch (error) {
      return handleError(error);
    }
  },
};

export default agriMindAPI;
