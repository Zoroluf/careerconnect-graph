import { Link, Route, Routes } from 'react-router-dom';
import DashboardPage from './pages/DashboardPage';
import PeoplePage from './pages/PeoplePage';
import ReferralPage from './pages/ReferralPage';
import PathPage from './pages/PathPage';
import RecommendationsPage from './pages/RecommendationsPage';

const navItems = [
  { to: '/', label: 'Dashboard' },
  { to: '/people', label: 'People Explorer' },
  { to: '/referrals', label: 'Referral Finder' },
  { to: '/path', label: 'Path Explorer' },
  { to: '/recommendations', label: 'Recommended Connections' },
];

function App() {
  return (
    <div className="min-h-screen bg-slate-950 text-slate-100">
      <nav className="border-b border-slate-800 bg-slate-900/80 backdrop-blur">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-4 py-4 sm:px-6 lg:px-8">
          <div>
            <h1 className="text-xl font-bold text-white">CareerConnect Graph</h1>
            <p className="text-sm text-slate-400">Graph-powered professional networking</p>
          </div>
          <div className="flex flex-wrap gap-2">
            {navItems.map((item) => (
              <Link
                key={item.to}
                to={item.to}
                className="rounded-full border border-slate-700 px-3 py-2 text-sm text-slate-300 transition hover:border-cyan-400 hover:text-cyan-300"
              >
                {item.label}
              </Link>
            ))}
          </div>
        </div>
      </nav>

      <main className="mx-auto max-w-7xl px-4 py-8 sm:px-6 lg:px-8">
        <Routes>
          <Route path="/" element={<DashboardPage />} />
          <Route path="/people" element={<PeoplePage />} />
          <Route path="/referrals" element={<ReferralPage />} />
          <Route path="/path" element={<PathPage />} />
          <Route path="/recommendations" element={<RecommendationsPage />} />
        </Routes>
      </main>
    </div>
  );
}

export default App;
