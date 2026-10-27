export default function LoadingSpinner({ label = 'Carregando...' }) {
    return (
        <div className="loading-wrap" role="status" aria-live="polite">
            <span className="spinner" aria-hidden="true" />
            <span>{label}</span>
        </div>
    );
}
