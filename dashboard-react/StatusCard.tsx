import React from 'react';
import { StatusCardProps } from './types';

export const StatusCard: React.FC<StatusCardProps> = ({
  title,
  value,
  changeValue,
  changeType,
  color,
  onIncrement,
  onDecrement
}) => {
  // Mapping color names to CSS classes for premium borders and glows
  const colorMap = {
    blue: 'border-blue-glow text-blue',
    purple: 'border-purple-glow text-purple',
    green: 'border-green-glow text-green',
    red: 'border-red-glow text-red'
  };

  // Rendering trend indicators
  const renderTrendIcon = () => {
    switch (changeType) {
      case 'up':
        return (
          <svg className="trend-icon text-green" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round">
            <line x1="7" y1="17" x2="17" y2="7"></line>
            <polyline points="7 7 17 7 17 17"></polyline>
          </svg>
        );
      case 'down':
        return (
          <svg className="trend-icon text-red" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round">
            <line x1="7" y1="7" x2="17" y2="17"></line>
            <polyline points="17 7 17 17 7 17"></polyline>
          </svg>
        );
      default:
        return null;
    }
  };

  return (
    <div className={`status-card ${colorMap[color]}`} tabIndex={0}>
      <div className="card-header">
        <h3 className="card-title">{title}</h3>
        <span className={`badge badge-${color}`}></span>
      </div>
      
      <div className="card-body">
        <div className="card-value">{value}</div>
        
        <div className="card-meta">
          <div className={`trend-container trend-${changeType}`}>
            {renderTrendIcon()}
            <span className="trend-value">{changeValue}</span>
          </div>
          
          {/* Controls to increment/decrement state */}
          {(onIncrement || onDecrement) && (
            <div className="card-controls" onClick={(e) => e.stopPropagation()}>
              {onDecrement && (
                <button 
                  onClick={onDecrement} 
                  className="control-btn" 
                  aria-label={`Decrement ${title}`}
                  title={`Decrement ${title}`}
                >
                  &minus;
                </button>
              )}
              {onIncrement && (
                <button 
                  onClick={onIncrement} 
                  className="control-btn" 
                  aria-label={`Increment ${title}`}
                  title={`Increment ${title}`}
                >
                  +
                </button>
              )}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
