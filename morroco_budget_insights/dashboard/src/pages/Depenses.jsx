import KPICard from '../components/charts/KPICard.jsx';
import TreemapChart from '../components/charts/TreemapChart.jsx';
import { narratives } from '../data/narratives.js';

const SECTEURS = [
  { label: 'Social',       value: '33,4', suffix: '% — 188 MMDH', sublabel: 'Éducation · Santé · Solidarité',   variant: 'blue'  },
  { label: 'Souveraineté', value: '28,0', suffix: '% — 158 MMDH', sublabel: 'Défense · Intérieur · Justice',    variant: 'red'   },
  { label: 'Économique',   value: '25,0', suffix: '% — 141 MMDH', sublabel: 'Finances · Agriculture · Commerce', variant: 'green' },
  { label: 'Infra',        value: '12,7', suffix: '% —  72 MMDH', sublabel: 'Équipement · Transport · Énergie',  variant: 'gold'  },
];

const TOP_MINISTERES = [
  { name: 'Éducation Nationale',    value: '104,4', pct: '19,8' },
  { name: 'Santé',                  value: '55,0',  pct: '10,4' },
  { name: 'Défense Nationale',      value: '68,3',  pct: '12,9' },
  { name: 'Intérieur',              value: '54,9',  pct: '10,4' },
  { name: 'Équipement et Eau',      value: '60,6',  pct: '11,5' },
];

export default function Depenses() {
  const n = narratives.depenses;
  return (
    <div>
      {/* Hero */}
      <section className="page-hero">
        <div className="page-hero-inner">
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', marginBottom: '1.25rem' }}>
            <div style={{ width: 3, height: 28, background: '#F59E0B', borderRadius: 2 }} />
            <span style={{ fontSize: '0.65rem', fontWeight: 700, letterSpacing: '0.15em', textTransform: 'uppercase', color: 'rgba(255,255,255,0.4)' }}>
              Dépenses publiques · Où va l'argent
            </span>
          </div>
          <h1 style={{ fontFamily: 'var(--font-display)', fontSize: 'clamp(1.8rem, 4vw, 3rem)', fontWeight: 900, color: '#fff', margin: 0, maxWidth: 700 }}>
            {n.title}
          </h1>
          <p style={{ marginTop: '1rem', color: 'rgba(255,255,255,0.55)', maxWidth: 580, fontSize: '0.9375rem', lineHeight: 1.75 }}>
            {n.lead}
          </p>

          {/* Top 5 ministères strip */}
          <div style={{ marginTop: '2rem', display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
            {TOP_MINISTERES.map(({ name, value, pct }) => (
              <div key={name} style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', background: 'rgba(255,255,255,0.06)', border: '1px solid rgba(255,255,255,0.1)', borderRadius: 4, padding: '0.4rem 0.75rem' }}>
                <span style={{ fontFamily: 'var(--font-display)', fontSize: '1rem', fontWeight: 800, color: '#FCD34D' }}>{value}</span>
                <span style={{ fontSize: '0.65rem', color: 'rgba(255,255,255,0.35)', lineHeight: 1.3 }}>{name}<br /><span style={{ color: '#F59E0B' }}>{pct} %</span></span>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Sectors KPIs */}
      <section style={{ background: 'var(--bg-section)', borderBottom: '1px solid var(--border)' }}>
        <div className="page-container" style={{ padding: '2rem' }}>
          <div style={{ marginBottom: '1rem' }}>
            <span style={{ fontSize: '0.65rem', fontWeight: 700, letterSpacing: '0.1em', textTransform: 'uppercase', color: 'var(--muted)' }}>
              Répartition par secteur
            </span>
          </div>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))', gap: '1rem' }}>
            {SECTEURS.map((k) => <KPICard key={k.label} {...k} />)}
          </div>
        </div>
      </section>

      {/* Treemap */}
      <section className="content-section">
        <div className="page-container">
          <div style={{ marginBottom: '1.5rem' }}>
            <span className="section-label">Pour 100 dirhams investis</span>
            <hr className="ruled" />
            <div style={{ display: 'flex', alignItems: 'baseline', justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.75rem' }}>
              <h2 style={{ fontFamily: 'var(--font-display)', fontSize: '1.75rem', fontWeight: 800, margin: 0 }}>
                L'arbre des dépenses publiques
              </h2>
              <span className="tag">39 ministères · 5 secteurs</span>
            </div>
            <p style={{ marginTop: '0.5rem', color: 'var(--muted)', fontSize: '0.875rem', maxWidth: 560 }}>
              La taille de chaque bloc est proportionnelle à la dépense. Cliquez pour explorer.
            </p>
          </div>
          <TreemapChart />
        </div>
      </section>

      {/* Analysis */}
      <section className="content-section alt-section">
        <div className="page-container">
          <span className="section-label">Analyse sectorielle</span>
          <hr className="ruled" />
          <div className="body-text" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))', gap: '2rem' }}>
            {n.paragraphs.map((p, i) => <p key={i}>{p}</p>)}
          </div>
        </div>
      </section>
    </div>
  );
}
