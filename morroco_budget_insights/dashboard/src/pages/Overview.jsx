import KPICard from '../components/charts/KPICard.jsx';
import SankeyChart from '../components/charts/SankeyChart.jsx';
import { narratives } from '../data/narratives.js';

const KPIS = [
  { label: 'Recettes ordinaires', value: '421,33', suffix: 'MMDH', sublabel: '+14,2 % vs LF 2025', variant: 'green' },
  { label: 'Budget Général',      value: '527,65', suffix: 'MMDH', sublabel: '39 ministères',      variant: 'dark'  },
  { label: 'Emprunts',            value: '106,32', suffix: 'MMDH', sublabel: '20,2 % du budget',   variant: 'red'   },
  { label: 'Ministères',          value: '39',     suffix: '',      sublabel: '5 secteurs',          variant: 'plain' },
];

export default function Overview() {
  const n = narratives.overview;

  return (
    <div>
      {/* ── HERO ── */}
      <section className="page-hero">
        <div className="page-hero-inner">
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', marginBottom: '1.25rem' }}>
            <div style={{ width: 3, height: 28, background: 'var(--red)', borderRadius: 2, flexShrink: 0 }} />
            <span style={{ fontSize: '0.65rem', fontWeight: 700, letterSpacing: '0.15em', textTransform: 'uppercase', color: 'rgba(255,255,255,0.4)', fontFamily: 'var(--font-body)' }}>
              Tableau de bord · Analyse budgétaire
            </span>
          </div>

          <h1 style={{ fontFamily: 'var(--font-display)', fontSize: 'clamp(2rem, 4vw, 3.25rem)', fontWeight: 900, color: '#fff', margin: 0, lineHeight: 1.1, maxWidth: 700 }}>
            {n.title}
          </h1>

          <p style={{ marginTop: '1rem', color: 'rgba(255,255,255,0.6)', maxWidth: 620, fontSize: '0.9375rem', lineHeight: 1.75 }}>
            {n.lead}
          </p>

          {/* Ticker strip */}
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: '1.5rem', marginTop: '2rem' }}>
            {[
              { k: 'Recettes fiscales',   v: '333,58 MMDH', c: '#10B981' },
              { k: 'Fonctionnement',       v: '~62 %',       c: 'rgba(255,255,255,0.5)' },
              { k: 'Investissement',       v: '~38 %',       c: 'rgba(255,255,255,0.5)' },
              { k: 'Secteur Social',       v: '33,4 %',      c: '#60A5FA' },
            ].map(({ k, v, c }) => (
              <div key={k} style={{ display: 'flex', flexDirection: 'column', gap: '0.15rem' }}>
                <span style={{ fontFamily: 'var(--font-mono)', fontSize: '0.6rem', color: 'rgba(255,255,255,0.3)', textTransform: 'uppercase', letterSpacing: '0.08em' }}>{k}</span>
                <span style={{ fontFamily: 'var(--font-display)', fontSize: '1.1rem', fontWeight: 800, color: c }}>{v}</span>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* ── KPI GRID ── */}
      <section style={{ background: 'var(--bg-section)', borderBottom: '1px solid var(--border)' }}>
        <div className="page-container" style={{ padding: '2rem' }}>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))', gap: '1rem' }}>
            {KPIS.map((k) => <KPICard key={k.label} {...k} />)}
          </div>
        </div>
      </section>

      {/* ── SANKEY ── */}
      <section className="content-section">
        <div className="page-container">
          <div style={{ marginBottom: '1.5rem' }}>
            <span className="section-label">Visualisation principale</span>
            <hr className="ruled" />
            <div style={{ display: 'flex', alignItems: 'baseline', justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.75rem' }}>
              <h2 style={{ fontFamily: 'var(--font-display)', fontSize: '1.75rem', fontWeight: 800, margin: 0, color: 'var(--ink)' }}>
                Flux du Budget Général
              </h2>
              <span className="tag">Sankey · ε ≤ 0,1 MMDH</span>
            </div>
            <p style={{ marginTop: '0.5rem', color: 'var(--muted)', fontSize: '0.875rem', maxWidth: 600 }}>
              De la source de revenu jusqu'à l'usage final — chaque flux est proportionnel à son montant réel.
            </p>
          </div>
          <SankeyChart />
        </div>
      </section>

      {/* ── ANALYSIS ── */}
      <section className="content-section alt-section">
        <div className="page-container">
          <span className="section-label">Analyse</span>
          <hr className="ruled" />
          <div className="body-text" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))', gap: '2rem' }}>
            {n.paragraphs.map((p, i) => <p key={i}>{p}</p>)}
          </div>
        </div>
      </section>
    </div>
  );
}
