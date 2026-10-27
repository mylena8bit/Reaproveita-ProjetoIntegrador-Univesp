export default function EmptyState({ title, description }) {
    return (
        <div className="empty-state" role="status" aria-live="polite">
            <strong>{title}</strong>
            {description ? <p>{description}</p> : null}
        </div>
    );
}
