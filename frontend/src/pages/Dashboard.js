import React, { useState, useEffect } from 'react';
import axios from 'axios';

function Dashboard() {
  const username = localStorage.getItem('username');
  const token = localStorage.getItem('token');
  const [selectedFile, setSelectedFile] = useState(null);
  const [files, setFiles] = useState([]);
  const [statusMessage, setStatusMessage] = useState('');

  // Axios instance with auth token
  const API = axios.create({
    baseURL: 'http://127.0.0.1:8000',
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });

  useEffect(() => {
    fetchFiles();
  }, []);

  const fetchFiles = async () => {
    try {
      const response = await API.get(`/list-files/${username}`);
      setFiles(response.data.files || []);
    } catch (error) {
      console.error("Error fetching files:", error);
      setStatusMessage("Failed to load files.");
    }
  };

  const handleFileChange = (e) => {
    setSelectedFile(e.target.files[0]);
  };

  const handleUpload = async () => {
    if (!selectedFile) return;
    const formData = new FormData();
    formData.append('file', selectedFile);
    formData.append('username', username);

    try {
      await API.post('/upload-file', formData);
      setStatusMessage('✅ File uploaded successfully');
      setSelectedFile(null);
      fetchFiles();
    } catch (error) {
      console.error("Upload error:", error);
      setStatusMessage('❌ File upload failed');
    }
  };

  const handleDeleteFile = async (filename) => {
    try {
      await API.delete('/delete-file', {
        params: { username, filename },
      });
      setStatusMessage('🗑️ File deleted');
      fetchFiles();
    } catch (error) {
      setStatusMessage('❌ Failed to delete file');
    }
  };

  const handleDownload = (filename) => {
    const url = `http://127.0.0.1:8000/download-file?username=${username}&filename=${filename}`;
    window.open(url, '_blank');
  };

  const handleCreateVM = async () => {
    try {
      await API.post('/create-vm', null, { params: { username } });
      setStatusMessage('🖥️ VM created');
    } catch (error) {
      setStatusMessage(error.response?.data?.detail || '❌ VM creation failed');
    }
  };

  const handleStartVM = async () => {
    try {
      await API.post('/start-vm', null, { params: { username } });
      setStatusMessage('▶️ VM started');
    } catch (error) {
      setStatusMessage(error.response?.data?.detail || '❌ Failed to start VM');
    }
  };

  const handleDeleteVM = async () => {
    try {
      await API.delete('/delete-vm', { params: { username } });
      setStatusMessage('🗑️ VM deleted');
    } catch (error) {
      setStatusMessage(error.response?.data?.detail || '❌ Failed to delete VM');
    }
  };

  return (
    <div style={styles.container}>
      <h2>Welcome, {username}</h2>
      {statusMessage && <p style={styles.status}>{statusMessage}</p>}

      {/* File Upload */}
      <div style={styles.section}>
        <h3>Upload File</h3>
        <input type="file" onChange={handleFileChange} />
        <button onClick={handleUpload} style={styles.button}>Upload</button>
      </div>

      {/* File List */}
      <div style={styles.section}>
        <h3>Your Files</h3>
        {files.length === 0 ? (
          <p>No files uploaded.</p>
        ) : (
          <ul>
            {files.map((file, idx) => (
              <li key={idx} style={styles.listItem}>
                {file}
                <button onClick={() => handleDownload(file)} style={styles.downloadBtn}>Download</button>
                <button onClick={() => handleDeleteFile(file)} style={styles.deleteBtn}>Delete</button>
              </li>
            ))}
          </ul>
        )}
      </div>

      {/* VM Actions */}
      <div style={styles.section}>
        <h3>Manage VM</h3>
        <button onClick={handleCreateVM} style={styles.button}>Create VM</button>
        <button onClick={handleStartVM} style={styles.button}>Start VM</button>
        <button onClick={handleDeleteVM} style={styles.button}>Delete VM</button>
      </div>
    </div>
  );
}

const styles = {
  container: {
    maxWidth: '600px',
    margin: '2rem auto',
    padding: '2rem',
    backgroundColor: '#f9f9f9',
    borderRadius: '10px',
    boxShadow: '0 2px 10px rgba(0,0,0,0.1)',
    fontFamily: 'Arial, sans-serif',
  },
  section: {
    marginBottom: '2rem',
  },
  button: {
    marginTop: '1rem',
    marginRight: '0.5rem',
    padding: '0.5rem 1rem',
    backgroundColor: '#007bff',
    color: '#fff',
    border: 'none',
    borderRadius: '5px',
    cursor: 'pointer',
  },
  deleteBtn: {
    marginLeft: '0.5rem',
    padding: '0.3rem 0.8rem',
    backgroundColor: 'red',
    color: '#fff',
    border: 'none',
    borderRadius: '4px',
    fontSize: '0.9rem',
    cursor: 'pointer',
  },
  downloadBtn: {
    marginLeft: '0.5rem',
    padding: '0.3rem 0.8rem',
    backgroundColor: '#28a745',
    color: '#fff',
    border: 'none',
    borderRadius: '4px',
    fontSize: '0.9rem',
    cursor: 'pointer',
  },
  listItem: {
    marginBottom: '0.5rem',
  },
  status: {
    color: '#333',
    backgroundColor: '#e7f3ff',
    padding: '0.7rem',
    borderRadius: '5px',
    marginBottom: '1rem',
    textAlign: 'center',
  },
};

export default Dashboard;
