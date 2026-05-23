import { narratives } from '../data/narratives.js';

export default function Methodologie() {
  const n = narratives.methodologie;
  return (
    <div>
      {/* Hero */}
      <section className="page-hero">
        <div className="page-hero-inner">
          <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', marginBottom: '1.25rem' }}>
            <div style={{ width: 3, height: 28, background: '#A78BFA', borderRadius: 2 }} />
            <span style={{ fontSize: '0.65rem', fontWeight: 700, letterSpacing: '0.15em', textTransform: 'uppercase', color: 'rgba(255,255,255,0.4)' }}>
              Méthode · Transparence · Sources
            </span>
          </div>
          <h1 style={{ fontFamily: 'var(--font-display)', fontSize: 'clamp(1.8rem, 4vw, 3rem)', fontWeight: 900, color: '#fff', margin: 0 }}>
            {n.title}
          </h1>
          <p style={{ marginTop: '1rem', color: 'rgba(255,255,255,0.55)', maxWidth: 580, fontSize: '0.9375rem', lineHeight: 1.75 }}>
            {n.lead}
          </p>
        </div>
      </section>

      {/* Sources + Pipeline side by side */}
      <section className="content-section">
        <div className="page-container" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))', gap: '3rem' }}>
          {/* Sources */}
          <div>
            <span className="section-label">Sources officielles</span>
            <hr className="ruled" />
            <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
              {n.sources.map((s, i) => (
                <div key={s.label} style={{ display: 'flex', gap: '1rem', alignItems: 'flex-start' }}>
                  <span style={{ fontFamily: 'var(--font-mono)', fontSize: '0.65rem', fontWeight: 700, color: 'var(--red)', background: 'var(--red-pale)', border: '1px solid rgba(193,39,45,0.2)', borderRadius: 2, padding: '0.2rem 0.5rem', flexShrink: 0, marginTop: 2 }}>
                    {String(i + 1).padStart(2, '0')}
                  </span>
                  <div>
                    <div style={{ fontWeight: 600, fontSize: '0.875rem', color: 'var(--ink)' }}>{s.label}</div>
                    <div style={{ fontFamily: 'var(--font-mono)', fontSize: '0.7rem', color: 'var(--muted)', marginTop: '0.2rem' }}>{s.ref}</div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Pipeline */}
          <div>
            <span className="section-label">Pipeline de traitement</span>
            <hr className="ruled" />
            <ol style={{ listStyle: 'none', margin: 0, padding: 0, display: 'flex', flexDirection: 'column', gap: '0' }}>
              {n.pipeline.map((step, i) => (
                <li key={i} style={{ display: 'flex', gap: '1rem', paddingBottom: '1rem', position: 'relative' }}>
                  {/* Vertical line */}
                  {i < n.pipeline.length - 1 && (
                    <div style={{ position: 'absolute', left: 16, top: 28, bottom: 0, width: 1, background: 'var(--border)' }} />
                  )}
                  <span style={{ width: 32, height: 32, borderRadius: '50%', background: 'var(--bg-dark)', color: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: 'var(--font-mono)', fontSize: '0.65rem', fontWeight: 700, flexShrink: 0 }}>
                    {i + 1}
                  </span>
                  <span style={{ fontSize: '0.875rem', color: 'var(--ink-soft)', paddingTop: '0.45rem' }}>{step}</span>
                </li>
              ))}
            </ol>
          </div>
        </div>
      </section>

      {/* Invariants table */}
      <section className="content-section alt-section">
        <div className="page-container">
          <span className="section-label">Invariants vérifiés automatiquement</span>
          <hr className="ruled" />
          <div style={{ overflowX: 'auto' }}>
            <table style={{ width: '100%', borderCollapse: 'collapse', fontFamily: 'var(--font-body)', fontSize: '0.875rem' }}>
              <thead>
                <tr style={{ borderBottom: '2px solid var(--ink)' }}>
                  {['Indicateur', 'Valeur cible', 'Contrôle appliqué'].map(h => (
                    <th key={h} style={{ textAlign: 'left', padding: '0.75rem 1rem', fontSize: '0.65rem', fontWeight: 700, letterSpacing: '0.08em', textTransform: 'uppercase', color: 'var(--muted)' }}>
                      {h}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {n.invariants.map((row, i) => (
                  <tr key={row.label} style={{ borderBottom: '1px solid var(--border)', background: i % 2 === 0 ? 'var(--bg-white)' : 'transparent' }}>
                    <td style={{ padding: '0.85rem 1rem', color: 'var(--ink)' }}>{row.label}</td>
                    <td style={{ padding: '0.85rem 1rem', fontFamily: 'var(--font-mono)', fontWeight: 700, color: 'var(--red)' }}>{row.value}</td>
                    <td style={{ padding: '0.85rem 1rem', fontFamily: 'var(--font-mono)', fontSize: '0.8rem', color: 'var(--muted)' }}>{row.check}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </section>

      {/* Taxonomy */}
      <section className="content-section">
        <div className="page-container">
          <span className="section-label">Classification sectorielle des ministères</span>
          <hr className="ruled" />
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(260px, 1fr))', gap: '1px', background: 'var(--border)', border: '1px solid var(--border)', borderRadius: 8, overflow: 'hidden' }}>
            {n.taxonomie.map(([secteur, content]) => (
              <div key={secteur} style={{ background: 'var(--bg-white)', padding: '1.25rem 1.5rem' }}>
                <div style={{ fontFamily: 'var(--font-display)', fontWeight: 800, fontSize: '1rem', color: 'var(--red)', marginBottom: '0.5rem' }}>
                  {secteur}
                </div>
                <div style={{ fontSize: '0.8rem', color: 'var(--muted)', lineHeight: 1.6 }}>{content}</div>
              </div>
            ))}
          </div>
          <p style={{ marginTop: '1rem', fontSize: '0.75rem', color: 'var(--muted)', fontFamily: 'var(--font-mono)' }}>
            Matching par limites de mot après normalisation (MAJUSCULES, sans accents) — voir{' '}
            <code style={{ background: 'var(--bg-section)', padding: '0.1rem 0.35rem', borderRadius: 2, border: '1px solid var(--border)' }}>
              scripts/02_clean.py
            </code>
          </p>
        </div>
      </section>
    </div>
  );
}
