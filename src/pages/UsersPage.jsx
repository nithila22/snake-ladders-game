import React, { useState, useEffect } from 'react';
import API from '../api';
import { ListTodo, CheckSquare, X } from 'lucide-react';
import LoadingSkeleton from '../components/LoadingSkeleton';
import Toast from '../components/Toast';

const mockUsers = [
  { id: 1, username: 'Alex Chen', email: 'alex@example.com', avatar_url: '', status: 'active' },
  { id: 2, username: 'Maria Garcia', email: 'maria@example.com', avatar_url: '', status: 'active' },
  { id: 3, username: 'Liam Patel', email: 'liam@example.com', avatar_url: '', status: 'banned' },
  { id: 4, username: 'Sofia Rossi', email: 'sofia@example.com', avatar_url: '', status: 'active' },
  { id: 5, username: 'Noah Kim', email: 'noah@example.com', avatar_url: '', status: 'active' }
];

const UsersPage = () => {
  const [items, setItems] = useState([]);
  const [search, setSearch] = useState('');
  const [filter, setFilter] = useState('all');
  const [loading, setLoading] = useState(true);
  const [toast, setToast] = useState(null);

  useEffect(() => {
    const fetchUsers = async () => {
      try {
        const res = await API.get('/users?limit=100');
        setItems(res.data.items || mockUsers);
      } catch (err) {
        setToast({ msg: 'Failed to load users.', type: 'error' });
        setItems(mockUsers);
      }
      setLoading(false);
    };
    fetchUsers();
  }, []);

  const filtered = items.filter(u => {
    const matchesSearch = u.username.toLowerCase().includes(search.toLowerCase()) || u.email.toLowerCase().includes(search.toLowerCase());
    const matchesFilter = filter === 'all' ? true : u.status === filter;
    return matchesSearch && matchesFilter;
  });

  return (
    <div>
      <div className="flex justify-between items-center mb-4">
        <h1 className="text-2xl font-semibold text-slate-900 dark:text-white">Users</h1>
        <button className="btn-primary flex items-center gap-1.5">
          <CheckSquare size={16} /> Add User
        </button>
      </div>
      <div className="flex gap-4 mb-4">
        <input
          type="text"
          placeholder="Search by name or email"
          value={search}
          onChange={e => setSearch(e.target.value)}
          className="input"
        />
        <select value={filter} onChange={e => setFilter(e.target.value)} className="input">
          <option value="all">All</option>
          <option value="active">Active</option>
          <option value="banned">Banned</option>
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
          {filtered.map(user => (
            <div key={user.id} className="bg-white dark:bg-slate-800 rounded-xl border border-slate-100 dark:border-slate-700 p-4 flex items-center justify-between hover:shadow-sm transition-shadow">
              <div className="flex items-center gap-3">
                <div className="w-9 h-9 rounded-lg bg-indigo-50 dark:bg-indigo-900/30 flex items-center justify-center">
                  <ListTodo size={18} className="text-indigo-600" />
                </div>
                <div>
                  <p className="text-sm font-semibold text-slate-900 dark:text-white">{user.username}</p>
                  <p className="text-xs text-slate-500 dark:text-slate-400">{user.email}</p>
                </div>
              </div>
              <span className={`text-sm font-bold ${user.status === 'active' ? 'text-emerald-600' : 'text-red-600'}`}>{user.status}</span>
            </div>
          ))}
        </div>
      )}
      <Toast toast={toast} />
    </div>
  );
};

export default UsersPage;
