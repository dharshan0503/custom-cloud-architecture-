import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://127.0.0.1:8000';

// Upload a file
export async function uploadFile(username, file) {
  const formData = new FormData();
  formData.append('username', username);
  formData.append('file', file);

  const response = await axios.post(`${API_URL}/upload-file`, formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
  return response.data;
}

// List all files for a user
export async function listFiles(username) {
  const response = await axios.get(`${API_URL}/list-files/${username}`);
  return response.data.files;
}

// Delete a file
export async function deleteFile(username, filename) {
  const response = await axios.delete(`${API_URL}/delete-file`, {
    params: { username, filename },
  });
  return response.data;
}
