import React, { useState } from 'react';
import axios from 'axios'; // ✅ ADD THIS LINE
import { uploadFile, listFiles, deleteFile } from '../api/storage';

const FileManager = () => {
  const [username, setUsername] = useState('');
  const [file, setFile] = useState(null);
  const [files, setFiles] = useState([]);
  const [status, setStatus] = useState('');
  const [deleteName, setDeleteName] = useState('');

  const handleUpload = async () => {
    if (!file || !username) {
      setStatus("Username and file are required");
      return;
    }

    const formData = new FormData();
    formData.append("username", username);
    formData.append("file", file);

    try {
      const res = await axios.post('/upload-file', formData);
      setStatus(res.data.message);
      setFile(null);
      fetchFiles();
    } catch (err) {
      setStatus("Upload failed: " + (err.response?.data?.detail || err.message));
    }
  };

  const fetchFiles = async () => {
    if (!username) {
      setStatus("Enter username first");
      return;
    }

    try {
      const res = await axios.get(`/list-files/${username}`);
      setFiles(res.data.files);
      setStatus("Files fetched successfully");
    } catch (err) {
      setStatus("Failed to list files");
    }
  };

  const handleDelete = async () => {
    if (!username || !deleteName) {
      setStatus("Username and filename required to delete");
      return;
    }

    try {
      const res = await axios.delete('/delete-file', {
        params: {
          username,
          filename: deleteName
        }
      });
      setStatus(res.data.message);
      fetchFiles();
    } catch (err) {
      setStatus("Delete failed");
    }
  };

  return (
    <div>
      <h2>File Manager</h2>
      <input
        type="text"
        placeholder="Enter Username"
        value={username}
        onChange={(e) => setUsername(e.target.value)}
      /><br /><br />

      <input
        type="file"
        onChange={(e) => setFile(e.target.files[0])}
      />
      <button onClick={handleUpload}>Upload File</button>

      <hr />
      <button onClick={fetchFiles}>List Files</button>
      <ul>
        {files.map((f, idx) => (
          <li key={idx}>{f}</li>
        ))}
      </ul>

      <hr />
      <input
        type="text"
        placeholder="Filename to delete"
        value={deleteName}
        onChange={(e) => setDeleteName(e.target.value)}
      />
      <button onClick={handleDelete}>Delete File</button>

      <p>{status}</p>
    </div>
  );
};

export default FileManager;
