import { BrowserRouter, Routes, Route } from 'react-router-dom';
import Header from './components/layout/Header.jsx';
import Footer from './components/layout/Footer.jsx';
import Overview from './pages/Overview.jsx';
import Recettes from './pages/Recettes.jsx';
import Depenses from './pages/Depenses.jsx';
import Methodologie from './pages/Methodologie.jsx';

export default function App() {
  return (
    <BrowserRouter>
      <div style={{ minHeight: '100vh', display: 'flex', flexDirection: 'column', background: 'var(--bg)' }}>
        <Header />
        <main style={{ flex: 1 }}>
          <Routes>
            <Route path="/"             element={<Overview />} />
            <Route path="/recettes"     element={<Recettes />} />
            <Route path="/depenses"     element={<Depenses />} />
            <Route path="/methodologie" element={<Methodologie />} />
          </Routes>
        </main>
        <Footer />
      </div>
    </BrowserRouter>
  );
}
