import axios from 'axios';

const API = axios.create({
  baseURL: 'http://127.0.0.1:8000', // Local FastAPI backend
});

// Signup
export const signup = async (username, password) => {
  const response = await API.post('/signup', {
    username,
    password,
  });
  return response.data;
};

// Login (using form-encoded data for FastAPI)
export const login = async (username, password) => {
  const formData = new URLSearchParams();
  formData.append('username', username);
  formData.append('password', password);

  const response = await API.post('/login', formData, {
    headers: {
      'Content-Type': 'application/x-www-form-urlencoded',
    },
  });

  return response.data.access_token;
};

// Set token in Authorization header
export const setAuthToken = (token) => {
  if (token) {
    API.defaults.headers.common['Authorization'] = `Bearer ${token}`;
  } else {
    delete API.defaults.headers.common['Authorization'];
  }
};

export default API;
