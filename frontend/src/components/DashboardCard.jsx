export default function DashboardCard({ label, value, hint, tone = 'green', icon = '•' }) {
    return (
        <article className={`dashboard-card dashboard-card-${tone}`}>
            <div className="dashboard-card-top">
                <span className="dashboard-icon">{icon}</span>
                <span className="dashboard-label">{label}</span>
            </div>
            <strong className="dashboard-value">{value}</strong>
            {hint ? <small>{hint}</small> : null}
        </article>
    );
}
