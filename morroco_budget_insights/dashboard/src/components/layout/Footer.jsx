export default function Footer() {
  return (
    <footer style={{
      background: 'var(--bg-dark)',
      color: 'rgba(255,255,255,0.35)',
      borderTop: '3px solid var(--red)',
      padding: '2rem 0',
    }}>
      <div className="page-container" style={{ display: 'flex', flexWrap: 'wrap', gap: '1.5rem', alignItems: 'flex-start', justifyContent: 'space-between' }}>
        {/* Left */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.4rem' }}>
          <span style={{ fontFamily: 'var(--font-display)', fontSize: '1rem', fontWeight: 800, color: '#fff' }}>
            Budget Maroc 2026
          </span>
          <span style={{ fontSize: '0.75rem', lineHeight: 1.6 }}>
            Analyse data-journalistique du Projet de Loi de Finances 2026.
          </span>
        </div>

        {/* Center — sources */}
        <div style={{ fontSize: '0.7rem', lineHeight: 2, fontFamily: 'var(--font-mono)' }}>
          <div style={{ color: 'rgba(255,255,255,0.5)', marginBottom: '0.25rem', textTransform: 'uppercase', letterSpacing: '0.08em', fontSize: '0.6rem' }}>Sources</div>
          <div>Note de présentation PLF 2026 — MEF</div>
          <div>Bulletin BCPLF2026 — Cour des Comptes</div>
          <div>SLF-23 — Lois de Finances 2024 &amp; 2025</div>
        </div>

        {/* Right — invariants */}
        <div style={{ fontSize: '0.7rem', lineHeight: 2, fontFamily: 'var(--font-mono)' }}>
          <div style={{ color: 'rgba(255,255,255,0.5)', marginBottom: '0.25rem', textTransform: 'uppercase', letterSpacing: '0.08em', fontSize: '0.6rem' }}>Vérifications</div>
          <div>Recettes : 421,33 MMDH ±0,5</div>
          <div>Dépenses : 527,65 MMDH ancrage strict</div>
          <div>Conservation Sankey : ε ≤ 0,1 MMDH</div>
        </div>
      </div>

      {/* Bottom line */}
      <div className="page-container" style={{ marginTop: '1.5rem', paddingTop: '1rem', borderTop: '1px solid rgba(255,255,255,0.06)', fontSize: '0.65rem', fontFamily: 'var(--font-mono)', color: 'rgba(255,255,255,0.2)' }}>
        Données publiques officielles — Ministère de l'Économie et des Finances du Maroc · Licence MIT
      </div>
    </footer>
  );
}
