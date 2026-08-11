import { useEffect, useState } from 'react';
import api from '../api';

export default function RecommendationsPage() {
  const [name, setName] = useState('Ava Patel');
  const [recommendations, setRecommendations] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    handleSearch();
  }, []);

  const handleSearch = async () => {
    setLoading(true);
    setError('');
    try {
      const response = await api.get(`/recommended-connections/${encodeURIComponent(name)}`);
      setRecommendations(response.data);
    } catch (err) {
      setError(err.response?.data?.detail || 'Unable to generate recommendations');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="rounded-2xl border border-slate-800 bg-slate-900/70 p-6">
        <h2 className="text-2xl font-semibold text-white">Recommended Connections</h2>
        <p className="mt-2 text-slate-400">See likely collaborators based on mutual connections, shared skills, and common projects.</p>
        <div className="mt-4 flex flex-col gap-3 sm:flex-row">
          <input value={name} onChange={(event) => setName(event.target.value)} className="flex-1 rounded-xl border border-slate-700 bg-slate-950 px-4 py-3 text-slate-100 outline-none focus:border-cyan-400" placeholder="Enter person name" />
          <button onClick={handleSearch} className="rounded-xl bg-cyan-600 px-4 py-3 font-medium text-white hover:bg-cyan-500">Generate</button>
        </div>
      </div>

      {loading ? <div className="text-slate-300">Generating recommendations...</div> : null}
      {error ? <div className="rounded-xl border border-rose-700 bg-rose-950/30 p-4 text-rose-300">{error}</div> : null}
      <div className="grid gap-4 md:grid-cols-2">
        {recommendations.map((item) => (
          <div key={item.name} className="rounded-2xl border border-slate-800 bg-slate-900/70 p-5">
            <p className="text-lg font-semibold text-white">{item.name}</p>
            <p className="mt-1 text-sm text-slate-400">{item.location}</p>
            <p className="mt-3 text-sm text-cyan-200">{item.reason}</p>
            <div className="mt-3 flex flex-wrap gap-2">
              {item.shared_skills?.map((skill) => <span key={skill} className="rounded-full bg-cyan-950/40 px-3 py-1 text-sm text-cyan-200">{skill}</span>)}
            </div>
            <p className="mt-3 text-sm text-slate-400">Mutual connection: {item.mutual_connection}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
