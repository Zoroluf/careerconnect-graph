import { useEffect, useState } from 'react';
import api from '../api';

function StatCard({ label, value, accent }) {
  return (
    <div className={`rounded-2xl border border-slate-800 bg-slate-900/70 p-6 shadow-lg ${accent}`}>
      <p className="text-sm uppercase tracking-wide text-slate-400">{label}</p>
      <p className="mt-3 text-3xl font-semibold text-white">{value}</p>
    </div>
  );
}

export default function DashboardPage() {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    api
      .get('/dashboard')
      .then((response) => setStats(response.data))
      .catch((err) => setError(err.response?.data?.detail || 'Unable to load dashboard'))
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return <div className="text-slate-300">Loading dashboard...</div>;
  }

  if (error) {
    return <div className="rounded-2xl border border-rose-700 bg-rose-950/30 p-6 text-rose-300">{error}</div>;
  }

  return (
    <div className="space-y-8">
      <div className="rounded-3xl border border-cyan-500/20 bg-gradient-to-br from-cyan-950 to-slate-900 p-8 shadow-2xl">
        <p className="text-sm uppercase tracking-[0.3em] text-cyan-300">CareerConnect Graph</p>
        <h2 className="mt-3 text-3xl font-semibold text-white">Explore professionals through relationship-driven discovery.</h2>
        <p className="mt-3 max-w-2xl text-slate-300">Navigate people, referrals, paths, and recommendations using a graph-native network model.</p>
      </div>

      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-5">
        <StatCard label="Total People" value={stats?.total_people ?? 0} accent="" />
        <StatCard label="Total Companies" value={stats?.total_companies ?? 0} accent="" />
        <StatCard label="Total Skills" value={stats?.total_skills ?? 0} accent="" />
        <StatCard label="Total Projects" value={stats?.total_projects ?? 0} accent="" />
        <StatCard label="Total Connections" value={stats?.total_connections ?? 0} accent="" />
      </div>
    </div>
  );
}
