import { useEffect, useState } from 'react';
import SectionTitle from '../components/SectionTitle';
import HeroSection from '../components/HeroSection';
import StatCard from '../components/StatCard';
import { api } from '../services/api';

const howItWorks = [
    { step: '01', title: 'Cadastro da doação', description: 'Registre alimentos excedentes com categoria, quantidade, local e data de validade.' },
    { step: '02', title: 'Seleção da instituição', description: 'Conecte a doação à instituição ideal para a distribuição local.' },
    { step: '03', title: 'Destinação', description: 'Acompanhe a quantidade e o histórico de entrega em um único fluxo.' },
    { step: '04', title: 'Indicadores', description: 'Monitore o impacto em tempo real com métricas operacionais e de alcance.' },
];

const benefits = [
    'Redução do desperdício',
    'Impacto social',
    'Transparência',
    'Dados para tomada de decisão',
];

export default function HomePage() {
    const [metrics, setMetrics] = useState(null);
    const [error, setError] = useState('');

    useEffect(() => {
        api.getDashboardMetrics()
            .then(setMetrics)
            .catch((err) => setError(err.message));
    }, []);

    const heroMetrics = metrics ?? {
        total_donations: 0,
        total_institutions: 0,
        available_donations: 0,
        handled_donations: 0,
        total_food_quantity_donated: 0,
    };

    return (
        <div className="page-shell">
            <HeroSection metrics={heroMetrics} />

            <section className="info-panel">
                <SectionTitle
                    eyebrow="Resumo operacional"
                    title="Indicadores principais"
                    description="Dados atualizados em tempo real para orientar a logística de distribuição e o impacto da operação."
                />
                {error ? <p className="error-box">{error}</p> : null}
                <div className="stats-grid compact-grid">
                    <StatCard label="Doações totais" value={metrics?.total_donations ?? '...'} tone="green" />
                    <StatCard label="Instituições atendidas" value={metrics?.total_institutions ?? '...'} tone="mint" />
                    <StatCard label="Disponíveis" value={metrics?.available_donations ?? '...'} tone="teal" />
                    <StatCard label="Reaproveitados" value={metrics?.handled_donations ?? '...'} tone="dark" />
                </div>
            </section>

            <section className="content-section">
                <SectionTitle
                    eyebrow="Como funciona"
                    title="Um fluxo simples para transformar excedente em ação"
                    description="A operação foi pensada para reduzir atrito, aumentar a visibilidade e facilitar a decisão de destinação."
                />
                <div className="steps-grid">
                    {howItWorks.map((item) => (
                        <article key={item.step} className="step-card">
                            <span className="step-number">{item.step}</span>
                            <h3>{item.title}</h3>
                            <p>{item.description}</p>
                        </article>
                    ))}
                </div>
            </section>

            <section className="content-section split-section">
                <div>
                    <SectionTitle
                        eyebrow="Benefícios"
                        title="Impacto social e operacional"
                        description="Mais do que uma ferramenta de cadastro: a plataforma organiza a cadeia de doação e oferece clareza ao processo."
                    />
                    <div className="benefits-list">
                        {benefits.map((benefit) => (
                            <div key={benefit} className="benefit-item">
                                <span className="check-icon">✓</span>
                                <span>{benefit}</span>
                            </div>
                        ))}
                    </div>
                </div>

                <div className="impact-panel">
                    <h3>Impacto gerado</h3>
                    <div className="impact-metric-box">
                        <strong>1.200+</strong>
                        <span>pessoas impactadas</span>
                    </div>
                    <div className="impact-metric-box muted-box">
                        <strong>32%</strong>
                        <span>redução de desperdício</span>
                    </div>
                    <div className="impact-metric-box muted-box">
                        <strong>9</strong>
                        <span>doações registradas</span>
                    </div>
                </div>
            </section>
        </div>
    );
}