import { useMemo } from 'react';
import createPlotlyComponent from 'react-plotly.js/factory';
import Plotly from 'plotly.js-dist-min';
import { usePlotlyFigure } from '../../hooks/usePlotlyFigure.js';

const Plot = createPlotlyComponent(Plotly);
const HEIGHT = 680;

const LOADING = (
  <div style={{ height: HEIGHT, display: 'flex', alignItems: 'center', justifyContent: 'center', color: 'var(--muted)', fontFamily: 'var(--font-mono)', fontSize: '0.8rem', gap: '0.5rem' }}>
    <span style={{ display: 'inline-block', width: 16, height: 16, border: '2px solid var(--border)', borderTopColor: 'var(--red)', borderRadius: '50%', animation: 'spin 0.8s linear infinite' }} />
    Chargement du Treemap…
  </div>
);

export default function TreemapChart() {
  const { figure, error, loading } = usePlotlyFigure('treemap_figure');

  const layout = useMemo(() => {
    if (!figure) return null;
    return {
      ...figure.layout,
      autosize: true,
      paper_bgcolor: 'rgba(0,0,0,0)',
      plot_bgcolor:  'rgba(0,0,0,0)',
      font: { family: 'Inter, system-ui, sans-serif', size: 12, color: '#3D3D3D' },
      margin: { l: 12, r: 12, t: 12, b: 12 },
    };
  }, [figure]);

  if (loading) return <div className="chart-wrap">{LOADING}</div>;

  if (error) {
    return (
      <div className="chart-wrap" style={{ height: HEIGHT, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: '0.75rem', padding: '2rem' }}>
        <div style={{ width: 40, height: 40, borderRadius: '50%', background: 'var(--red-pale)', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '1.2rem' }}>⚠</div>
        <div style={{ fontFamily: 'var(--font-mono)', fontSize: '0.8rem', color: 'var(--muted)', textAlign: 'center' }}>
          Impossible de charger treemap_figure.json — {error}
          <br />Lancez le pipeline Python pour générer les données.
        </div>
      </div>
    );
  }

  return (
    <div className="chart-wrap">
      <Plot
        data={figure.data}
        layout={layout}
        config={{ displaylogo: false, responsive: true, displayModeBar: 'hover' }}
        useResizeHandler
        style={{ width: '100%', height: HEIGHT }}
      />
    </div>
  );
}
