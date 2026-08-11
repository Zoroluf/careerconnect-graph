import { useState } from 'react';
import api from '../api';

export default function PathPage() {
  const [start, setStart] = useState('Ava Patel');
  const [end, setEnd] = useState('Lily Foster');
  const [path, setPath] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const findPath = async () => {
    setLoading(true);
    setError('');
    try {
      const response = await api.get('/shortest-path', { params: { start_person: start, end_person: end } });
      setPath(response.data.path || []);
    } catch (err) {
      setError(err.response?.data?.detail || 'Unable to calculate shortest path');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="rounded-2xl border border-slate-800 bg-slate-900/70 p-6">
        <h2 className="text-2xl font-semibold text-white">Network Path Explorer</h2>
        <p className="mt-2 text-slate-400">Find the shortest relationship path between two people.</p>
        <div className="mt-4 grid gap-3 md:grid-cols-2">
          <input value={start} onChange={(event) => setStart(event.target.value)} className="rounded-xl border border-slate-700 bg-slate-950 px-4 py-3 text-slate-100 outline-none focus:border-cyan-400" placeholder="Start person" />
          <input value={end} onChange={(event) => setEnd(event.target.value)} className="rounded-xl border border-slate-700 bg-slate-950 px-4 py-3 text-slate-100 outline-none focus:border-cyan-400" placeholder="End person" />
        </div>
        <button onClick={findPath} className="mt-4 rounded-xl bg-cyan-600 px-4 py-3 font-medium text-white hover:bg-cyan-500">Find Path</button>
      </div>

      {loading ? <div className="text-slate-300">Calculating shortest path...</div> : null}
      {error ? <div className="rounded-xl border border-rose-700 bg-rose-950/30 p-4 text-rose-300">{error}</div> : null}
      {path.length > 0 ? (
        <div className="rounded-2xl border border-slate-800 bg-slate-900/70 p-6">
          <h3 className="text-lg font-semibold text-white">Shortest Path</h3>
          <div className="mt-4 flex flex-wrap gap-2">
            {path.map((node, index) => (
              <div key={`${node}-${index}`} className="flex items-center gap-2 rounded-full border border-cyan-500/20 bg-cyan-950/30 px-3 py-2 text-sm text-cyan-100">
                <span>{node}</span>
                {index < path.length - 1 ? <span>→</span> : null}
              </div>
            ))}
          </div>
        </div>
      ) : null}
    </div>
  );
}
