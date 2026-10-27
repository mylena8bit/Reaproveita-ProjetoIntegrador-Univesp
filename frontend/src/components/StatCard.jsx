export default function StatCard({ label, value, hint, tone = 'green' }) {
    return (
        <article className={`stat-card stat-card-${tone}`}>
            <span className="stat-label">{label}</span>
            <strong className="stat-value">{value}</strong>
            {hint ? <small>{hint}</small> : null}
        </article>
    );
}