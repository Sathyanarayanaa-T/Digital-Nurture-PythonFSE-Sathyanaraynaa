import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import { Dashboard } from './Dashboard';
import { DataViewer } from './DataViewer';

// Simple Settings component to display on /settings route
const SettingsView: React.FC = () => (
  <div className="settings-panel">
    <h3>System Settings</h3>
    <p className="subtitle">Configure database integrations, CORS permissions, and security parameters.</p>
    
    <div className="settings-card">
      <h4>General Config</h4>
      <div className="config-item">
        <span>API Base URL</span>
        <code>http://127.0.0.1:8081</code>
      </div>
      <div className="config-item">
        <span>CORS Allowed Origins</span>
        <code>http://localhost:5173</code>
      </div>
      <div className="config-item">
        <span>Security JWT Expiry</span>
        <code>30 Minutes</code>
      </div>
    </div>
  </div>
);

// Main Layout routing structure
export const AppRouter: React.FC = () => {
  return (
    <Router>
      <div className="app-layout">
        
        {/* Navigation bar with declarative Link elements preventing full page loads */}
        <nav className="routing-nav">
          <div className="nav-brand">Aether Portal</div>
          <div className="nav-links">
            <Link to="/" className="nav-route">Home Console</Link>
            <Link to="/settings" className="nav-route">System Settings</Link>
          </div>
        </nav>

        {/* Route switcher mapping URL paths to components */}
        <div className="route-content">
          <Routes>
            <Route 
              path="/" 
              element={
                <div className="dashboard-grid-container">
                  <Dashboard />
                  <div style={{ marginTop: '30px' }}>
                    <DataViewer />
                  </div>
                </div>
              } 
            />
            <Route path="/settings" element={<SettingsView />} />
          </Routes>
        </div>

      </div>
    </Router>
  );
};
