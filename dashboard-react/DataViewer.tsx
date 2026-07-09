import React, { useState, useEffect } from 'react';

interface User {
  id: number;
  username: string;
  email: string;
}

export const DataViewer: React.FC = () => {
  const [users, setUsers] = useState<User[]>([]);
  const [isLoading, setIsLoading] = useState<boolean>(true);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  useEffect(() => {
    // Instantiate AbortController to cleanly cancel the request if the component unmounts
    const controller = new AbortController();
    const signal = controller.signal;

    const fetchUsers = async () => {
      setIsLoading(true);
      setErrorMsg(null);
      
      try {
        const response = await fetch('http://127.0.0.1:8081/users/', { 
          signal,
          headers: {
            'Content-Type': 'application/json'
          }
        });

        if (!response.ok) {
          throw new Error(`HTTP Error status: ${response.status}`);
        }

        const data = await response.json();
        setUsers(data);
      } catch (err: any) {
        // Only update error state if the request wasn't explicitly aborted
        if (err.name !== 'AbortError') {
          setErrorMsg(
            err.message || 'Unable to connect to the backend server. Please verify the service is running locally on port 8000.'
          );
        }
      } finally {
        setIsLoading(false);
      }
    };

    fetchUsers();

    // Clean up side-effect: abort fetch on component unmount
    return () => {
      controller.abort();
    };
  }, []); // Empty dependency array ensures this effect runs ONLY once on component mount

  if (isLoading) {
    return (
      <div className="loader-container">
        <span className="spinner"></span>
        <p>Retrieving user profiles from backend...</p>
      </div>
    );
  }

  if (errorMsg) {
    return (
      <div className="error-container">
        <div className="error-icon">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="8" x2="12" y2="12"></line><line x1="12" y1="16" x2="12.01" y2="16"></line></svg>
        </div>
        <h4>Service Connection Interrupted</h4>
        <p>{errorMsg}</p>
        <button onClick={() => window.location.reload()} className="action-btn">Retry Connection</button>
      </div>
    );
  }

  return (
    <div className="data-viewer-card">
      <div className="widget-header">
        <h3>Connected Database Records</h3>
        <span className="badge-count">{users.length} Active Records</span>
      </div>
      
      {users.length === 0 ? (
        <p className="no-data-msg">Database is connected, but no user records were found.</p>
      ) : (
        <div className="table-container">
          <table className="data-table">
            <thead>
              <tr>
                <th>ID</th>
                <th>Username</th>
                <th>Email Address</th>
              </tr>
            </thead>
            <tbody>
              {users.map((user) => (
                <tr key={user.id}>
                  <td><code>#{user.id}</code></td>
                  <td><strong>{user.username}</strong></td>
                  <td>{user.email}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
};
