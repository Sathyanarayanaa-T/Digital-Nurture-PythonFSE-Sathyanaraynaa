import React, { useState } from 'react';
import { StatusCard } from './StatusCard';
import { Metric } from './types';

export const Dashboard: React.FC = () => {
  // 1. Parent state containing an array of system metrics
  const [metrics, setMetrics] = useState<Metric[]>([
    { id: 'm1', title: 'Active Connections', value: 34, changeType: 'up', changeValue: '+8.2% vs last hour', color: 'blue' },
    { id: 'm2', title: 'Daily Registrations', value: 1482, changeType: 'up', changeValue: '+12.4% vs last week', color: 'purple' },
    { id: 'm3', title: 'API Success Rate', value: 99, unit: '%', changeType: 'neutral', changeValue: 'Optimal', color: 'green' },
    { id: 'm4', title: 'Failed Requests', value: 3, changeType: 'down', changeValue: '-42% decrease', color: 'red' }
  ]);

  // 2. State variable for toggling visual "Dark Mode" theme
  const [darkMode, setDarkMode] = useState<boolean>(true);

  // 3. Helper to update numeric metric values interactively
  const handleUpdateValue = (id: string, increment: boolean) => {
    setMetrics((prevMetrics) =>
      prevMetrics.map((metric) => {
        if (metric.id === id) {
          const delta = increment ? 1 : -1;
          const newValue = Math.max(0, metric.value + delta); // Clamp to positive numbers
          return {
            ...metric,
            value: newValue,
            // Dynamically alter change metadata when updated by the user
            changeValue: `Manually modified: ${increment ? 'Increased' : 'Decreased'}`
          };
        }
        return metric;
      })
    );
  };

  // Helper to add a new custom metric dynamically (showcasing state extension)
  const handleAddMetric = () => {
    const colors: ('blue' | 'purple' | 'green' | 'red')[] = ['blue', 'purple', 'green', 'red'];
    const randomColor = colors[Math.floor(Math.random() * colors.length)];
    const newId = `m${Date.now()}`;
    const newMetric: Metric = {
      id: newId,
      title: `Custom Metric #${metrics.length + 1}`,
      value: Math.floor(Math.random() * 100),
      changeType: 'neutral',
      changeValue: 'Freshly initialized',
      color: randomColor
    };
    setMetrics([...metrics, newMetric]);
  };

  // Helper to remove a metric by ID
  const handleRemoveMetric = (id: string) => {
    setMetrics(metrics.filter((m) => m.id !== id));
  };

  return (
    <div className={`dashboard-wrapper ${darkMode ? 'theme-dark' : 'theme-light'}`}>
      
      {/* Dashboard Toolbar: Theme toggling and quick metrics configuration */}
      <header className="dashboard-header">
        <div className="title-block">
          <h2>React Operational Console</h2>
          <p>Scaffolded SPA component using declarative functional states.</p>
        </div>
        
        <div className="action-row">
          <button 
            className="action-btn secondary" 
            onClick={handleAddMetric}
            title="Create and append a new metric item"
          >
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round"><line x1="12" y1="5" x2="12" y2="19"></line><line x1="5" y1="12" x2="19" y2="12"></line></svg>
            Add Random Card
          </button>
          
          <button 
            className="action-btn theme-toggle" 
            onClick={() => setDarkMode(!darkMode)}
            aria-label="Toggle Dark Mode Theme"
          >
            {darkMode ? (
              <>
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><circle cx="12" cy="12" r="5"></circle><line x1="12" y1="1" x2="12" y2="3"></line><line x1="12" y1="21" x2="12" y2="23"></line><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line><line x1="1" y1="12" x2="3" y2="12"></line><line x1="21" y1="12" x2="23" y2="12"></line><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line></svg>
                <span>Light Theme</span>
              </>
            ) : (
              <>
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg>
                <span>Dark Theme</span>
              </>
            )}
          </button>
        </div>
      </header>

      {/* 4. Mapping loop over operational metrics using unique keys */}
      <section className="metrics-grid" aria-label="Live Metrics Status Panels">
        {metrics.map((metric) => (
          <div key={metric.id} className="card-container">
            <StatusCard
              title={metric.title}
              value={metric.unit ? `${metric.value}${metric.unit}` : metric.value}
              changeValue={metric.changeValue}
              changeType={metric.changeType}
              color={metric.color}
              onIncrement={() => handleUpdateValue(metric.id, true)}
              onDecrement={() => handleUpdateValue(metric.id, false)}
            />
            {/* Context action to delete custom generated cards */}
            {metric.id.startsWith('m17') || metric.id.length > 5 ? (
              <button 
                onClick={() => handleRemoveMetric(metric.id)} 
                className="delete-card-badge"
                title="Remove Card"
              >
                &times;
              </button>
            ) : null}
          </div>
        ))}
      </section>

      {/* Empty State Banner if all metrics are deleted */}
      {metrics.length === 0 && (
        <div className="empty-state">
          <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="8" x2="12" y2="12"></line><line x1="12" y1="16" x2="12.01" y2="16"></line></svg>
          <h3>No Active Metrics</h3>
          <p>All status metrics have been removed. Click "Add Random Card" above to regenerate telemetry.</p>
        </div>
      )}
    </div>
  );
};
