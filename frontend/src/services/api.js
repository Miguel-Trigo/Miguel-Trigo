import axios from 'axios';

const API_BASE = process.env.REACT_APP_BACKEND_URL + '/api';

// Configure axios defaults
axios.defaults.timeout = 10000;

// Course API
export const courseAPI = {
  getCurriculum: async () => {
    try {
      const response = await axios.get(`${API_BASE}/curriculum`);
      return response.data;
    } catch (error) {
      console.error('Error fetching curriculum:', error);
      throw error;
    }
  },

  getLessons: async () => {
    try {
      const response = await axios.get(`${API_BASE}/lessons`);
      return response.data;
    } catch (error) {
      console.error('Error fetching lessons:', error);
      throw error;
    }
  },

  getLesson: async (id) => {
    try {
      const response = await axios.get(`${API_BASE}/lessons/${id}`);
      return response.data;
    } catch (error) {
      console.error('Error fetching lesson:', error);
      throw error;
    }
  }
};

// FAQ API
export const faqAPI = {
  getFAQs: async () => {
    try {
      const response = await axios.get(`${API_BASE}/faqs`);
      return response.data;
    } catch (error) {
      console.error('Error fetching FAQs:', error);
      throw error;
    }
  },

  getFAQCategories: async () => {
    try {
      const response = await axios.get(`${API_BASE}/faqs/categories`);
      return response.data;
    } catch (error) {
      console.error('Error fetching FAQ categories:', error);
      throw error;
    }
  }
};

// Chat API
export const chatAPI = {
  createSession: async () => {
    try {
      const response = await axios.post(`${API_BASE}/chat/session`);
      return response.data;
    } catch (error) {
      console.error('Error creating chat session:', error);
      throw error;
    }
  },

  sendMessage: async (sessionId, message) => {
    try {
      const response = await axios.post(`${API_BASE}/chat/message`, {
        sessionId,
        message
      });
      return response.data;
    } catch (error) {
      console.error('Error sending chat message:', error);
      throw error;
    }
  },

  getHistory: async (sessionId) => {
    try {
      const response = await axios.get(`${API_BASE}/chat/session/${sessionId}`);
      return response.data;
    } catch (error) {
      console.error('Error fetching chat history:', error);
      throw error;
    }
  }
};

// Health check
export const healthAPI = {
  check: async () => {
    try {
      const response = await axios.get(`${API_BASE}/health`);
      return response.data;
    } catch (error) {
      console.error('Error checking API health:', error);
      throw error;
    }
  }
};