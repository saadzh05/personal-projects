const VARIANTS = {
  red:   { bg: 'var(--red-pale)',   border: 'rgba(193,39,45,0.2)',   label: 'var(--red-dark)',   value: 'var(--red)',   sub: 'var(--red)' },
  green: { bg: 'var(--green-pale)', border: 'rgba(0,98,51,0.2)',     label: 'var(--green-dark)', value: 'var(--green)', sub: 'var(--green)' },
  gold:  { bg: 'var(--gold-pale)',  border: 'rgba(184,134,11,0.2)',  label: 'var(--gold)',       value: 'var(--gold)',  sub: 'var(--gold)' },
  blue:  { bg: 'var(--blue-pale)',  border: 'rgba(29,78,216,0.2)',   label: 'var(--blue)',       value: 'var(--blue)',  sub: 'var(--blue)' },
  dark:  { bg: 'var(--bg-dark)',    border: 'transparent',           label: 'rgba(255,255,255,0.5)', value: '#fff',    sub: 'rgba(255,255,255,0.5)' },
  plain: { bg: 'var(--bg-white)',   border: 'var(--border)',         label: 'var(--muted)',      value: 'var(--ink)',   sub: 'var(--muted)' },
};

export default function KPICard({
  label,
  value,
  suffix = 'MMDH',
  sublabel = null,
  variant = 'plain',
}) {
  const v = VARIANTS[variant] || VARIANTS.plain;

  return (
    <div
      style={{
        background: v.bg,
        border: `1px solid ${v.border}`,
        borderRadius: 'var(--radius-md)',
        padding: '1.5rem 1.75rem',
        display: 'flex',
        flexDirection: 'column',
        gap: '0.5rem',
        boxShadow: 'var(--shadow-sm)',
        transition: 'transform 0.18s, box-shadow 0.18s',
      }}
      onMouseEnter={e => { e.currentTarget.style.transform = 'translateY(-3px)'; e.currentTarget.style.boxShadow = 'var(--shadow-md)'; }}
      onMouseLeave={e => { e.currentTarget.style.transform = ''; e.currentTarget.style.boxShadow = 'var(--shadow-sm)'; }}
    >
      {/* Label */}
      <div style={{
        fontSize: '0.65rem',
        fontWeight: 700,
        letterSpacing: '0.1em',
        textTransform: 'uppercase',
        color: v.label,
        fontFamily: 'var(--font-body)',
      }}>
        {label}
      </div>

      {/* Value + suffix */}
      <div style={{ display: 'flex', alignItems: 'baseline', gap: '0.4rem' }}>
        <span style={{
          fontFamily: 'var(--font-display)',
          fontSize: '2.5rem',
          fontWeight: 900,
          lineHeight: 1,
          color: v.value,
          letterSpacing: '-0.02em',
        }}>
          {value}
        </span>
        {suffix && (
          <span style={{
            fontSize: '0.8rem',
            fontWeight: 600,
            color: v.sub,
            fontFamily: 'var(--font-mono)',
            opacity: 0.7,
          }}>
            {suffix}
          </span>
        )}
      </div>

      {/* Sublabel */}
      {sublabel && (
        <div style={{ fontSize: '0.75rem', color: v.sub, opacity: 0.75, fontFamily: 'var(--font-mono)' }}>
          {sublabel}
        </div>
      )}
    </div>
  );
}
