import { useEffect, useMemo, useState } from 'react';
import api from '../api';

export default function PeoplePage() {
  const [people, setPeople] = useState([]);
  const [search, setSearch] = useState('');
  const [selectedName, setSelectedName] = useState('');
  const [profile, setProfile] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    api.get('/people').then((response) => {
      setPeople(response.data);
      if (response.data[0]) {
        setSelectedName(response.data[0].name);
      }
    }).catch((err) => setError(err.response?.data?.detail || 'Unable to load people')).finally(() => setLoading(false));
  }, []);

  useEffect(() => {
    if (!selectedName) return;
    setLoading(true);
    api.get(`/person/${encodeURIComponent(selectedName)}`)
      .then((response) => setProfile(response.data))
      .catch((err) => setError(err.response?.data?.detail || 'Unable to load profile'))
      .finally(() => setLoading(false));
  }, [selectedName]);

  const filteredPeople = useMemo(() => {
    return people.filter((person) => person.name.toLowerCase().includes(search.toLowerCase()));
  }, [people, search]);

  if (loading && !profile) {
    return <div className="text-slate-300">Loading people explorer...</div>;
  }

  return (
    <div className="space-y-6">
      <div className="rounded-2xl border border-slate-800 bg-slate-900/70 p-6">
        <h2 className="text-2xl font-semibold text-white">People Explorer</h2>
        <p className="mt-2 text-slate-400">Search professionals and inspect their company, skills, projects, and network.</p>
        <input
          value={search}
          onChange={(event) => setSearch(event.target.value)}
          placeholder="Search by name"
          className="mt-4 w-full rounded-xl border border-slate-700 bg-slate-950 px-4 py-3 text-slate-100 outline-none focus:border-cyan-400"
        />
      </div>

      <div className="grid gap-6 lg:grid-cols-[1fr_1.5fr]">
        <div className="space-y-3 rounded-2xl border border-slate-800 bg-slate-900/70 p-4">
          {filteredPeople.length === 0 ? (
            <div className="text-slate-400">No people matched your search.</div>
          ) : (
            filteredPeople.map((person) => (
              <button
                key={person.id}
                onClick={() => setSelectedName(person.name)}
                className={`flex w-full items-center justify-between rounded-xl border px-4 py-3 text-left transition ${selectedName === person.name ? 'border-cyan-400 bg-cyan-950/30' : 'border-slate-800 bg-slate-950/40 hover:border-slate-600'}`}
              >
                <span>{person.name}</span>
                <span className="text-sm text-slate-400">{person.location}</span>
              </button>
            ))
          )}
        </div>

        <div className="rounded-2xl border border-slate-800 bg-slate-900/70 p-6">
          {error ? <div className="text-rose-300">{error}</div> : profile ? (
            <div className="space-y-6">
              <div>
                <h3 className="text-2xl font-semibold text-white">{profile.profile.name}</h3>
                <p className="text-slate-400">{profile.profile.email}</p>
                <p className="text-sm text-cyan-300">{profile.profile.location}</p>
              </div>

              <div className="grid gap-4 md:grid-cols-2">
                <div className="rounded-xl border border-slate-800 bg-slate-950/40 p-4">
                  <p className="text-sm uppercase tracking-wide text-slate-400">Company</p>
                  <p className="mt-2 font-medium text-white">{profile.company.name}</p>
                  <p className="text-sm text-slate-400">{profile.company.industry}</p>
                </div>
                <div className="rounded-xl border border-slate-800 bg-slate-950/40 p-4">
                  <p className="text-sm uppercase tracking-wide text-slate-400">Skills</p>
                  <div className="mt-2 flex flex-wrap gap-2">
                    {profile.skills.map((skill) => <span key={skill} className="rounded-full bg-cyan-950/40 px-3 py-1 text-sm text-cyan-200">{skill}</span>)}
                  </div>
                </div>
              </div>

              <div className="rounded-xl border border-slate-800 bg-slate-950/40 p-4">
                <p className="text-sm uppercase tracking-wide text-slate-400">Projects</p>
                <ul className="mt-3 space-y-2 text-sm text-slate-300">
                  {profile.projects.map((project) => <li key={project}>• {project}</li>)}
                </ul>
              </div>

              <div className="rounded-xl border border-slate-800 bg-slate-950/40 p-4">
                <p className="text-sm uppercase tracking-wide text-slate-400">Direct Connections</p>
                <ul className="mt-3 space-y-2 text-sm text-slate-300">
                  {profile.direct_connections.map((connection) => <li key={connection}>• {connection}</li>)}
                </ul>
              </div>
            </div>
          ) : <div className="text-slate-400">Select a person to view their profile.</div>}
        </div>
      </div>
    </div>
  );
}
