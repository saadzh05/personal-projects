import KPICard from '../components/charts/KPICard.jsx';
import SankeyChart from '../components/charts/SankeyChart.jsx';
import { narratives } from '../data/narratives.js';

const KPIS = [
  { label: 'Impôts directs (IR+IS)',    value: '165,69', suffix: 'MMDH', sublabel: '+17,7 % vs LF 2025', variant: 'green' },
  { label: 'Impôts indirects (TVA+TIC)',value: '167,89', suffix: 'MMDH', sublabel: '+15,0 % vs LF 2025', variant: 'green' },
  { label: 'Recettes non fiscales',     value: '45,24',  suffix: 'MMDH', sublabel: '+15,6 % vs LF 2025', variant: 'gold'  },
  { label: 'Emprunts (déficit)',         value: '106,32', suffix: 'MMDH', sublabel: '20,2 % du budget',   variant: 'red'   },
];

const BREAKDOWN = [
  { k: 'Sur 100 DH de recettes', v: '79,8 DH',  label: 'viennent de l\'impôt' },
  { k: 'Sur 100 DH dépensés',    v: '20,2 DH',  label: 'sont empruntés'       },
  { k: 'Progression fiscale',    v: '+14,2 %',  label: 'vs Loi de Finances 2025' },
];

export default function Recettes() {
  const n = narratives.recettes;
  return (
    <div>
      {/* Hero */}
      <section className="page-hero">
        <div className="page-hero-inner">
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', marginBottom: '1.25rem' }}>
            <div style={{ width: 3, height: 28, background: '#10B981', borderRadius: 2 }} />
            <span style={{ fontSize: '0.65rem', fontWeight: 700, letterSpacing: '0.15em', textTransform: 'uppercase', color: 'rgba(255,255,255,0.4)' }}>
              Recettes publiques · D'où vient l'argent
            </span>
          </div>
          <h1 style={{ fontFamily: 'var(--font-display)', fontSize: 'clamp(1.8rem, 4vw, 3rem)', fontWeight: 900, color: '#fff', margin: 0, maxWidth: 680 }}>
            {n.title}
          </h1>
          <p style={{ marginTop: '1rem', color: 'rgba(255,255,255,0.55)', maxWidth: 580, fontSize: '0.9375rem', lineHeight: 1.75 }}>
            {n.lead}
          </p>

          {/* Quick facts */}
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: '2rem', marginTop: '2rem' }}>
            {BREAKDOWN.map(({ k, v, label }) => (
              <div key={k} style={{ borderLeft: '2px solid #10B981', paddingLeft: '0.75rem' }}>
                <div style={{ fontFamily: 'var(--font-mono)', fontSize: '0.6rem', color: 'rgba(255,255,255,0.3)', textTransform: 'uppercase', letterSpacing: '0.08em' }}>{k}</div>
                <div style={{ fontFamily: 'var(--font-display)', fontSize: '1.5rem', fontWeight: 900, color: '#6EE7B7', lineHeight: 1.1 }}>{v}</div>
                <div style={{ fontSize: '0.7rem', color: 'rgba(255,255,255,0.4)', marginTop: '0.15rem' }}>{label}</div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* KPIs */}
      <section style={{ background: 'var(--bg-section)', borderBottom: '1px solid var(--border)' }}>
        <div className="page-container" style={{ padding: '2rem' }}>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))', gap: '1rem' }}>
            {KPIS.map((k) => <KPICard key={k.label} {...k} />)}
          </div>
        </div>
      </section>

      {/* Sankey */}
      <section className="content-section">
        <div className="page-container">
          <div style={{ marginBottom: '1.5rem' }}>
            <span className="section-label">Sources de financement</span>
            <hr className="ruled" />
            <h2 style={{ fontFamily: 'var(--font-display)', fontSize: '1.75rem', fontWeight: 800, margin: 0 }}>
              Comment l'État finance son budget
            </h2>
          </div>
          <SankeyChart />
        </div>
      </section>

      {/* Analysis */}
      <section className="content-section alt-section">
        <div className="page-container">
          <span className="section-label">Analyse économique</span>
          <hr className="ruled" />
          <div className="body-text" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))', gap: '2rem' }}>
            {n.paragraphs.map((p, i) => <p key={i}>{p}</p>)}
          </div>
        </div>
      </section>
    </div>
  );
}
