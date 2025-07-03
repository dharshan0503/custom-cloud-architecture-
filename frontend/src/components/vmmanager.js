import React, { useState } from 'react';
import { createVM, deleteVM, startVM } from '../api/vm'; // ✅ Using your centralized API

const VmManager = () => {
  const [username, setUsername] = useState('');
  const [status, setStatus] = useState('');

  const handleCreateVM = async () => {
    try {
      const res = await createVM(username);
      setStatus(res.data.message);
    } catch (err) {
      setStatus(err.response?.data?.detail || 'Failed to create VM');
    }
  };

  const handleDeleteVM = async () => {
    try {
      const res = await deleteVM(username);
      setStatus(res.data.message);
    } catch (err) {
      setStatus(err.response?.data?.detail || 'Failed to delete VM');
    }
  };

  const handleStartVM = async () => {
    try {
      const res = await startVM(username);
      setStatus(res.data.message);
    } catch (err) {
      setStatus(err.response?.data?.detail || 'Failed to start VM');
    }
  };

  return (
    <div>
      <h2>VM Manager</h2>
      <input
        type="text"
        placeholder="Enter your username"
        value={username}
        onChange={(e) => setUsername(e.target.value)}
      />
      <br /><br />
      <button onClick={handleCreateVM}>Create VM</button>
      <button onClick={handleStartVM}>Start VM</button>
      <button onClick={handleDeleteVM}>Delete VM</button>
      <p>{status}</p>
    </div>
  );
};

export default VmManager;
