export interface Metric {
  id: string;
  title: string;
  value: number;
  unit?: string;
  changeType: 'up' | 'down' | 'neutral';
  changeValue: string;
  color: 'blue' | 'purple' | 'green' | 'red';
}

export interface StatusCardProps {
  title: string;
  value: string | number;
  changeValue: string;
  changeType: 'up' | 'down' | 'neutral';
  color: 'blue' | 'purple' | 'green' | 'red';
  onIncrement?: () => void;
  onDecrement?: () => void;
}
