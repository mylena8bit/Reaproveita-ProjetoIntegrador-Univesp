import { NavLink } from 'react-router-dom';

const navItems = [
    { to: '/', label: 'Home' },
    { to: '/donations', label: 'Doações' },
    { to: '/institutions', label: 'Instituições' },
    { to: '/destinations', label: 'Destinação' },
    { to: '/dashboard', label: 'Dashboard' },
];

export default function Navbar() {
    return (
        <header className="topbar">
            <div className="brand-block">
                <div className="brand-mark" aria-label="Logo do Reaproveita">♻️</div>
                <div>
                    <p className="eyebrow">Projeto Integrador UNIVESP</p>
                    <h1>Reaproveita</h1>
                </div>
            </div>

            <nav className="nav" aria-label="Navegação principal">
                {navItems.map((item) => (
                    <NavLink key={item.to} to={item.to} end={item.to === '/'}>
                        {item.label}
                    </NavLink>
                ))}
            </nav>
        </header>
    );
}
