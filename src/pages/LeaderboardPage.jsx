import React, { useState, useEffect } from 'react';
import API from '../api';
import { Star, CheckSquare, X } from 'lucide-react';
import LoadingSkeleton from '../components/LoadingSkeleton';
import Toast from '../components/Toast';

const mockLeaderboard = [
  { user_id: 1, username: 'Alex Chen', win_rate: 0.78, games_played: 120, wins: 94 },
  { user_id: 2, username: 'Maria Garcia', win_rate: 0.65, games_played: 98, wins: 64 },
  { user_id: 3, username: 'Liam Patel', win_rate: 0.55, games_played: 80, wins: 44 },
  { user_id: 4, username: 'Sofia Rossi', win_rate: 0.72, games_played: 110, wins: 79 },
  { user_id: 5, username: 'Noah Kim', win_rate: 0.60, games_played: 90, wins: 54 }
];

const LeaderboardPage = () => {
  const [items, setItems] = useState([]);
  const [search, setSearch] = useState('');
  const [loading, setLoading] = useState(true);
  const [toast, setToast] = useState(null);

  useEffect(() => {
    const fetchLeaderboard = async () => {
      try {
        const res = await API.get('/leaderboard?limit=100');
        setItems(res.data.items || mockLeaderboard);
      } catch (err) {
        setToast({ msg: 'Failed to load leaderboard.', type: 'error' });
        setItems(mockLeaderboard);
      }
      setLoading(false);
    };
    fetchLeaderboard();
  }, []);

  const filtered = items.filter(e => e.username.toLowerCase().includes(search.toLowerCase()));

  return (
    <div>
      <div className="flex justify-between items-center mb-4">
        <h1 className="text-2xl font-semibold text-slate-900 dark:text-white">Leaderboard</h1>
        <button className="btn-primary flex items-center gap-1.5">
          <Star size={16} /> Refresh
        </button>
      </div>
      <div className="flex gap-4 mb-4">
        <input
          type="text"
          placeholder="Search by username"
          value={search}
          onChange={e => setSearch(e.target.value)}
          className="input"
        />
      </div>
      {loading ? (
        <LoadingSkeleton rows={5} />
      ) : filtered.length === 0 ? (
        <div className="text-center py-10 text-slate-500 dark:text-slate-400">
          <X size={48} className="mx-auto mb-4" />
          <p>No results found</p>
        </div>
      ) : (
        <div className="space-y-3">
          {filtered.map(entry => (
            <div key={entry.user_id} className="bg-white dark:bg-slate-800 rounded-xl border border-slate-100 dark:border-slate-700 p-4 flex items-center justify-between hover:shadow-sm transition-shadow">
              <div className="flex items-center gap-3">
                <div className="w-9 h-9 rounded-lg bg-indigo-50 dark:bg-indigo-900/30 flex items-center justify-center">
                  <Star size={18} className="text-indigo-600" />
                </div>
                <div>
                  <p className="text-sm font-semibold text-slate-900 dark:text-white">{entry.username}</p>
                  <p className="text-xs text-slate-500 dark:text-slate-400">Games: {entry.games_played} · Wins: {entry.wins}</p>
                </div>
              </div>
              <span className="text-sm font-bold text-indigo-600">{(entry.win_rate * 100).toFixed(1)}%</span>
            </div>
          ))}
        </div>
      )}
      <Toast toast={toast} />
    </div>
  );
};

export default LeaderboardPage;
