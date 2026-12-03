/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './templates/**/*.html',
    './website/**/*.py',
    './static/js/**/*.js',
  ],
  theme: {
    extend: {
      colors: {
        // Slate dark + navy accent
        canvas: '#0f172a',
        surface: '#1e293b',
        border: '#334155',
        hover: '#334155',
        accent: {
          DEFAULT: '#1e3a8a',
          hover: '#1e40af',
          soft: '#93c5fd',
        },
        content: {
          DEFAULT: '#f8fafc',
          muted: '#94a3b8',
        },
        status: {
          ok: '#22C55E',
        },
      },
      borderRadius: {
        sm: '6px',
        DEFAULT: '6px',
        md: '6px',
        lg: '6px',
        xl: '6px',
        '2xl': '6px',
        '3xl': '6px',
      },
      fontFamily: {
        sans: ['"Plus Jakarta Sans"', 'ui-sans-serif', 'system-ui', 'sans-serif'],
        mono: ['"IBM Plex Mono"', 'ui-monospace', 'monospace'],
      },
      boxShadow: {
        none: 'none',
        sm: 'none',
        DEFAULT: 'none',
        md: 'none',
        lg: 'none',
        xl: 'none',
        '2xl': 'none',
        inner: 'none',
      },
      maxWidth: {
        site: '90rem',
        'site-wide': '100rem',
        'site-max': '110rem',
      },
    },
  },
  plugins: [],
  corePlugins: {
    boxShadow: true,
  },
};
