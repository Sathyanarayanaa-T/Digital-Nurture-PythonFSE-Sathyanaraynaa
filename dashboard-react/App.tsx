import React from 'react';
import { AppRouter } from './AppRouter';
import './index.css';

const App: React.FC = () => {
  return (
    <main className="app-viewport">
      <AppRouter />
    </main>
  );
};

export default App;
