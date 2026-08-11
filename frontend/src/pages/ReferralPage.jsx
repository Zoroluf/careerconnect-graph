import { useState } from 'react';
import api from '../api';

export default function ReferralPage() {
  const [name, setName] = useState('Ava Patel');
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSearch = async () => {
    setLoading(true);
    setError('');
    try {
      const response = await api.get(`/referrals/${encodeURIComponent(name)}`);
      setResults(response.data);
    } catch (err) {
      setError(err.response?.data?.detail || 'Unable to find referrals');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="rounded-2xl border border-slate-800 bg-slate-900/70 p-6">
        <h2 className="text-2xl font-semibold text-white">Referral Finder</h2>
        <p className="mt-2 text-slate-400">Discover people reachable within one to three relationship hops.</p>
        <div className="mt-4 flex flex-col gap-3 sm:flex-row">
          <input value={name} onChange={(event) => setName(event.target.value)} className="flex-1 rounded-xl border border-slate-700 bg-slate-950 px-4 py-3 text-slate-100 outline-none focus:border-cyan-400" placeholder="Enter person name" />
          <button onClick={handleSearch} className="rounded-xl bg-cyan-600 px-4 py-3 font-medium text-white hover:bg-cyan-500">Find Referrals</button>
        </div>
      </div>

      {loading ? <div className="text-slate-300">Searching network...</div> : null}
      {error ? <div className="rounded-xl border border-rose-700 bg-rose-950/30 p-4 text-rose-300">{error}</div> : null}
      <div className="grid gap-4 md:grid-cols-2">
        {results.map((result) => (
          <div key={result.contact_name} className="rounded-2xl border border-slate-800 bg-slate-900/70 p-5">
            <p className="text-lg font-semibold text-white">{result.contact_name}</p>
            <p className="mt-2 text-sm text-slate-400">Company: {result.company_name}</p>
          </div>
        ))}
      </div>
      {!loading && !error && results.length === 0 ? <div className="text-slate-400">No referrals found for the selected person.</div> : null}
    </div>
  );
}
