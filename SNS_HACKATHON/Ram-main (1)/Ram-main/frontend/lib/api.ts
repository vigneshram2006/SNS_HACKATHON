import axios from 'axios';

const api = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8001',
  headers: {
    'Content-Type': 'application/json',
  },
});

export const getTransactions = async (userId: number = 1) => {
  try {
    const response = await api.get(`/transactions/?user_id=${userId}`);
    return response.data;
  } catch (error) {
    console.error("Error fetching transactions:", error);
    return [];
  }
};

export const addTransaction = async (data: any, userId: number = 1) => {
  try {
    const response = await api.post(`/transactions/?user_id=${userId}`, data);
    return response.data;
  } catch (error) {
    console.error("Error adding transaction:", error);
    throw error;
  }
};

export const getAnalytics = async (userId: number = 1) => {
  try {
    const response = await api.get(`/analytics/monthly?user_id=${userId}`);
    return response.data;
  } catch (error) {
    console.error("Error fetching analytics:", error);
    return null;
  }
};

export const generateInsights = async (userId: number = 1) => {
  try {
    const response = await api.post(`/ai/generate-insights?user_id=${userId}`);
    return response.data;
  } catch (error) {
    console.error("Error generating insights:", error);
    return null;
  }
};

export const chatAgent = async (message: string) => {
  try {
    const response = await api.post('/agent/chat', { message });
    return response.data;
  } catch (error) {
    console.error("Error in chat agent:", error);
    throw error;
  }
};

// --- Goals ---
export const getGoals = async (userId: number = 1) => {
  const response = await api.get(`/goals/?user_id=${userId}`);
  return response.data;
};

export const createGoal = async (data: any, userId: number = 1) => {
  const response = await api.post(`/goals/?user_id=${userId}`, data);
  return response.data;
};

export const aiGenerateGoal = async (userInput: string) => {
  const response = await api.post(`/ai/generate-goal`, { user_input: userInput });
  return response.data;
};

// --- Budgets ---
export const getBudgets = async (month?: string, userId: number = 1) => {
  const response = await api.get(`/budgets/?user_id=${userId}${month ? `&month=${month}` : ''}`);
  return response.data;
};

export const createBudget = async (data: any, userId: number = 1) => {
  const response = await api.post(`/budgets/?user_id=${userId}`, data);
  return response.data;
};

export const aiGenerateBudget = async (month: string) => {
  const response = await api.post(`/ai/generate-budget`, { month });
  return response.data;
};

export default api;
