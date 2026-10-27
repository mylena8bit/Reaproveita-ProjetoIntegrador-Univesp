import { Link } from 'react-router-dom';
import impactHome from '../assets/impact-home.jpg';

export default function HeroSection({ metrics }) {
    return (
        <section className="hero-shell">
            <div className="hero-copy">
                <p className="eyebrow eyebrow-contrast">Conectando excedentes a quem precisa</p>
                <h2>Transforme alimentos que sobraram em impacto real.</h2>
                <p className="hero-subtitle">
                    O Reaproveita ajuda organizações e instituições a registrar excedentes, identificar oportunidades de doação
                    e acompanhar o impacto em tempo real.
                </p>

                <div className="button-row">
                    <Link className="button primary" to="/donations">Cadastrar doação</Link>
                    <Link className="button secondary" to="/dashboard">Ver indicadores</Link>
                </div>

                <ul className="hero-meta" aria-label="Indicadores relevantes">
                    <li>
                        <strong>{metrics?.total_donations ?? 0}</strong>
                        <span>doações</span>
                    </li>
                    <li>
                        <strong>{metrics?.total_institutions ?? 0}</strong>
                        <span>instituições</span>
                    </li>
                    <li>
                        <strong>{metrics?.available_donations ?? 0}</strong>
                        <span>disponíveis</span>
                    </li>
                </ul>
            </div>

            <aside className="impact-card" aria-label="Resumo de impacto">
                <div className="impact-visual-wrap">
                    <img src={impactHome} alt="Impacto de doação de alimentos" className="home-illustration" />
                </div>

                <div className="impact-header">
                    <span className="impact-badge">Impacto</span>
                    <span className="impact-pill">+{metrics?.handled_donations ?? 0} já encaminhadas</span>
                </div>

                <div className="impact-metric">
                    <strong>{metrics?.total_donations ?? 0}</strong>
                    <span>doações registradas</span>
                </div>

                <div className="impact-list">
                    <div>
                        <span className="impact-label">Beneficiários</span>
                        <strong>+ 1.200</strong>
                    </div>
                    <div>
                        <span className="impact-label">Alimentos reaproveitados</span>
                        <strong>{metrics?.total_food_quantity_donated ?? 0} kg</strong>
                    </div>
                    <div>
                        <span className="impact-label">Desperdício reduzido</span>
                        <strong>32%</strong>
                    </div>
                </div>
            </aside>
        </section>
    );
}
