import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://127.0.0.1:8000';

// Create a new VM for a user
export async function createVM(username) {
  const response = await axios.post(`${API_URL}/create-vm`, null, {
    params: { username },
  });
  return response.data;
}

// Start a VM for a user
export async function startVM(username) {
  const response = await axios.post(`${API_URL}/start-vm`, null, {
    params: { username },
  });
  return response.data;
}

// Delete a user's VM
export async function deleteVM(username) {
  const response = await axios.delete(`${API_URL}/delete-vm`, {
    params: { username },
  });
  return response.data;
}
