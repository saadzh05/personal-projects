/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx,ts,tsx}'],
  theme: {
    extend: {
      colors: {
        // Brand
        red:    'var(--red)',
        green:  'var(--green)',
        gold:   'var(--gold)',
        blue:   'var(--blue)',
        // Text
        ink:    'var(--ink)',
        muted:  'var(--muted)',
        // Backgrounds
        bg:        'var(--bg)',
        'bg-white': 'var(--bg-white)',
        'bg-section': 'var(--bg-section)',
        'bg-dark':  'var(--bg-dark)',
        // Borders
        border: 'var(--border)',
      },
      fontFamily: {
        display: ['"Playfair Display"', 'Georgia', 'serif'],
        sans:    ['Inter', 'system-ui', 'sans-serif'],
        mono:    ['"JetBrains Mono"', 'Menlo', 'monospace'],
      },
      maxWidth: {
        prose: '65ch',
        page:  'var(--max-w)',
      },
      borderRadius: {
        sm: 'var(--radius-sm)',
        md: 'var(--radius-md)',
      },
      boxShadow: {
        sm: 'var(--shadow-sm)',
        md: 'var(--shadow-md)',
        lg: 'var(--shadow-lg)',
      },
    },
  },
  plugins: [],
};
