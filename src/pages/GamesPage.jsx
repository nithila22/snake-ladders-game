import React, { useState, useEffect } from 'react';
import API from '../api';
import { Zap, Calendar, X } from 'lucide-react';
import LoadingSkeleton from '../components/LoadingSkeleton';
import Toast from '../components/Toast';

const mockGames = [
  { id: 1, name: 'Adventure Quest', mode: 'Multiplayer', status: 'waiting', created_at: '2023-09-01' },
  { id: 2, name: 'Solo Sprint', mode: 'Solo', status: 'in_progress', created_at: '2023-09-03' },
  { id: 3, name: 'Team Battle', mode: 'Multiplayer', status: 'finished', created_at: '2023-08-28' },
  { id: 4, name: 'Quick Roll', mode: 'Solo', status: 'waiting', created_at: '2023-09-05' },
  { id: 5, name: 'Mystery Maze', mode: 'Multiplayer', status: 'in_progress', created_at: '2023-09-02' }
];

const GamesPage = () => {
  const [items, setItems] = useState([]);
  const [search, setSearch] = useState('');
  const [filter, setFilter] = useState('all');
  const [loading, setLoading] = useState(true);
  const [toast, setToast] = useState(null);

  useEffect(() => {
    const fetchGames = async () => {
      try {
        const res = await API.get('/games?limit=100');
        setItems(res.data.items || mockGames);
      } catch (err) {
        setToast({ msg: 'Failed to load games.', type: 'error' });
        setItems(mockGames);
      }
      setLoading(false);
    };
    fetchGames();
  }, []);

  const filtered = items.filter(g => {
    const matchesSearch = g.name.toLowerCase().includes(search.toLowerCase());
    const matchesFilter = filter === 'all' ? true : g.status === filter;
    return matchesSearch && matchesFilter;
  });

  return (
    <div>
      <div className="flex justify-between items-center mb-4">
        <h1 className="text-2xl font-semibold text-slate-900 dark:text-white">Games</h1>
        <button className="btn-primary flex items-center gap-1.5">
          <Zap size={16} /> Add Game
        </button>
      </div>
      <div className="flex gap-4 mb-4">
        <input
          type="text"
          placeholder="Search by game name"
          value={search}
          onChange={e => setSearch(e.target.value)}
          className="input"
        />
        <select value={filter} onChange={e => setFilter(e.target.value)} className="input">
          <option value="all">All</option>
          <option value="waiting">Waiting</option>
          <option value="in_progress">In Progress</option>
          <option value="finished">Finished</option>
        </select>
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
          {filtered.map(game => (
            <div key={game.id} className="bg-white dark:bg-slate-800 rounded-xl border border-slate-100 dark:border-slate-700 p-4 flex items-center justify-between hover:shadow-sm transition-shadow">
              <div className="flex items-center gap-3">
                <div className="w-9 h-9 rounded-lg bg-indigo-50 dark:bg-indigo-900/30 flex items-center justify-center">
                  <Zap size={18} className="text-indigo-600" />
                </div>
                <div>
                  <p className="text-sm font-semibold text-slate-900 dark:text-white">{game.name}</p>
                  <p className="text-xs text-slate-500 dark:text-slate-400">{game.mode} · {game.created_at}</p>
                </div>
              </div>
              <span className="text-sm font-bold capitalize">{game.status.replace('_', ' ')}</span>
            </div>
          ))}
        </div>
      )}
      <Toast toast={toast} />
    </div>
  );
};

export default GamesPage;
