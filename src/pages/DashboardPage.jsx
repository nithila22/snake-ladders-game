import React, { useState, useEffect } from 'react';
import API from '../api';
import StatCard from '../components/StatCard';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import LoadingSkeleton from '../components/LoadingSkeleton';
import Toast from '../components/Toast';

const DashboardPage = () => {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [toast, setToast] = useState(null);

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const res = await API.get('/stats/summary');
        setStats(res.data);
      } catch (err) {
        setToast({ msg: 'Failed to load stats.', type: 'error' });
      }
      setLoading(false);
    };
    fetchStats();
  }, []);

  const chartData = [
    { month: 'Jan', total: 840 },
    { month: 'Feb', total: 720 },
    { month: 'Mar', total: 1100 },
    { month: 'Apr', total: 890 },
    { month: 'May', total: 1240 },
    { month: 'Jun', total: 980 }
  ];

  return (
    <div>
      <h1 className="text-2xl font-semibold text-slate-900 dark:text-white mb-6">Dashboard</h1>
      {loading ? (
        <LoadingSkeleton rows={4} />
      ) : (
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-6">
          <StatCard type="users" label="Total Users" value={stats?.total_users || 0} change="+5% this week" />
          <StatCard type="games" label="Active Games" value={stats?.active_games || 0} change="+2% today" />
          <StatCard type="moves" label="Total Moves" value={stats?.total_moves || 0} change="+8% month" />
          <StatCard type="leaderboard" label="Leaderboard Entries" value={stats?.leaderboard_entries || 0} />
        </div>
      )}
      <div className="bg-white dark:bg-slate-800 rounded-xl border border-slate-100 dark:border-slate-700 p-5">
        <h3 className="font-semibold text-slate-900 dark:text-white mb-4">Monthly Overview</h3>
        <ResponsiveContainer width="100%" height={240}>
          <AreaChart data={chartData}>
            <defs>
              <linearGradient id="colorTotal" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#6366f1" stopOpacity={0.15} />
                <stop offset="95%" stopColor="#6366f1" stopOpacity={0} />
              </linearGradient>
            </defs>
            <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
            <XAxis dataKey="month" tick={{ fontSize: 12, fill: '#94a3b8' }} axisLine={false} tickLine={false} />
            <YAxis tick={{ fontSize: 12, fill: '#94a3b8' }} axisLine={false} tickLine={false} />
            <Tooltip contentStyle={{ background: '#1e293b', border: 'none', borderRadius: '8px', color: '#f1f5f9' }} />
            <Area type="monotone" dataKey="total" stroke="#6366f1" strokeWidth={2} fill="url(#colorTotal)" />
          </AreaChart>
        </ResponsiveContainer>
      </div>
      <Toast toast={toast} />
    </div>
  );
};

export default DashboardPage;
