import { Link } from 'react-router-dom';

export default function Footer() {
    return (
        <footer className="footer">
            <div>
                <strong>REAPROVEITA</strong>
                <p>
                    Sistema acadêmico para combate ao desperdício de alimentos e apoio a instituições sociais.
                </p>
                <p className="footer-meta">Projeto Integrador • UNIVESP</p>
            </div>
            <div className="footer-links">
                <Link to="/donations">Doações</Link>
                <Link to="/institutions">Instituições</Link>
                <Link to="/dashboard">Dashboard</Link>
            </div>
            <p className="footer-copyright">REAPROVEITA © 2026</p>
        </footer>
    );
}
