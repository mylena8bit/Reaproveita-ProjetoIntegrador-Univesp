import { useEffect, useState } from 'react';
import PageHeader from '../components/PageHeader';
import DashboardCard from '../components/DashboardCard';
import LoadingSpinner from '../components/LoadingSpinner';
import EmptyState from '../components/EmptyState';
import { api } from '../services/api';

export default function DashboardPage() {
    const [metrics, setMetrics] = useState(null);
    const [error, setError] = useState('');

    useEffect(() => {
        api.getDashboardMetrics()
            .then(setMetrics)
            .catch((err) => setError(err.message));
    }, []);

    return (
        <div className="page-stack">
            <PageHeader
                eyebrow="Indicadores"
                title="Dashboard operacional"
                description="Painel visual com métricas centrais da operação, estruturado para análise rápida e apresentação em banca."
            />

            {error ? <p className="error-box">{error}</p> : null}

            {!metrics && !error ? <LoadingSpinner label="Carregando indicadores..." /> : null}

            {metrics ? (
                <section className="dashboard-grid">
                    <DashboardCard label="Total de doações" value={metrics.total_donations} hint="Registros no sistema" tone="green" icon="↗" />
                    <DashboardCard label="Disponíveis" value={metrics.available_donations} hint="Aguardando destinação" tone="mint" icon="✓" />
                    <DashboardCard label="Tratadas" value={metrics.handled_donations} hint="Destinadas ou concluídas" tone="teal" icon="◎" />
                    <DashboardCard label="Instituições" value={metrics.total_institutions} hint="Entidades cadastradas" tone="dark" icon="▣" />
                    <DashboardCard label="Doação total" value={metrics.total_food_quantity_donated ?? 0} hint="Quantidade registrada" tone="gold" icon="◌" />
                </section>
            ) : null}

            {!metrics && error ? <EmptyState title="Sem dados para exibir" description="Não foi possível carregar os indicadores no momento." /> : null}
        </div>
    );
}