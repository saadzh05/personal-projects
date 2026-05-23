import { NavLink } from 'react-router-dom';

const NAV = [
  { to: '/',             label: "Vue d'ensemble", end: true  },
  { to: '/recettes',     label: 'Recettes',       end: false },
  { to: '/depenses',     label: 'Dépenses',       end: false },
  { to: '/methodologie', label: 'Méthodologie',   end: false },
];

export default function Header() {
  return (
    <header style={{ background: '#fff', borderBottom: '1px solid var(--border)' }}>
      {/* ── Top bar — brand + meta ── */}
      <div style={{ background: 'var(--bg-dark)', color: '#fff' }}>
        <div className="page-container" style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0.6rem 2rem' }}>
          {/* Flag bar + title */}
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
            {/* Moroccan flag mini */}
            <div style={{ display: 'flex', width: 28, height: 18, borderRadius: 2, overflow: 'hidden', flexShrink: 0, border: '1px solid rgba(255,255,255,0.15)' }}>
              <div style={{ flex: 1, background: '#C1272D' }} />
              <div style={{ flex: 1, background: '#006233', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                <span style={{ color: '#C1272D', fontSize: 7, lineHeight: 1 }}>✦</span>
              </div>
            </div>
            <span style={{ fontFamily: 'var(--font-display)', fontSize: '1.05rem', fontWeight: 800, letterSpacing: '-0.01em', color: '#fff' }}>
              Budget Maroc 2026
            </span>
            <span style={{ width: 1, height: 14, background: 'rgba(255,255,255,0.2)' }} />
            <span style={{ fontSize: '0.7rem', color: 'rgba(255,255,255,0.5)', letterSpacing: '0.08em', textTransform: 'uppercase' }}>
              Projet de Loi de Finances
            </span>
          </div>

          {/* Right meta */}
          <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
            <span style={{ fontFamily: 'var(--font-mono)', fontSize: '0.65rem', color: 'rgba(255,255,255,0.35)', letterSpacing: '0.05em' }}>
              Source MEF · Cour des Comptes
            </span>
            <span style={{
              fontFamily: 'var(--font-mono)',
              fontSize: '0.7rem',
              fontWeight: 600,
              color: '#C1272D',
              background: 'rgba(193,39,45,0.15)',
              border: '1px solid rgba(193,39,45,0.3)',
              borderRadius: 2,
              padding: '0.15rem 0.5rem',
            }}>
              527,65 MMDH
            </span>
          </div>
        </div>
      </div>

      {/* ── Nav tabs ── */}
      <div className="page-container" style={{ display: 'flex', alignItems: 'center', gap: '2rem', padding: '0 2rem' }}>
        {NAV.map(({ to, label, end }) => (
          <NavLink
            key={to}
            to={to}
            end={end}
            className={({ isActive }) =>
              'nav-tab' + (isActive ? ' nav-tab-active' : '')
            }
          >
            {label}
          </NavLink>
        ))}

        {/* Spacer + date chip */}
        <div style={{ marginLeft: 'auto', paddingBottom: '0.5rem' }}>
          <span className="source-chip">PLF 2026 · Maroc</span>
        </div>
      </div>
    </header>
  );
}
