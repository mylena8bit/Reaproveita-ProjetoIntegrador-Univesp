import { useEffect, useMemo, useState } from 'react';
import SectionTitle from '../components/SectionTitle';
import { api } from '../services/api';

const initialForm = {
    donation_id: '',
    institution_id: '',
    quantity_destined: '',
    destination_date: '',
    observation: '',
};

export default function DestinationsPage() {
    const [donations, setDonations] = useState([]);
    const [institutions, setInstitutions] = useState([]);
    const [destinations, setDestinations] = useState([]);
    const [form, setForm] = useState(initialForm);
    const [message, setMessage] = useState('');
    const [error, setError] = useState('');

    const loadData = () => {
        Promise.all([api.getDonations(), api.getInstitutions(), api.getDestinations()])
            .then(([donationsData, institutionsData, destinationsData]) => {
                setDonations(donationsData);
                setInstitutions(institutionsData);
                setDestinations(destinationsData);
            })
            .catch((err) => setError(err.message));
    };

    useEffect(() => {
        loadData();
    }, []);

    const selectableDonations = useMemo(
        () => donations.filter((donation) => donation.status !== 'CONCLUIDA' && donation.status !== 'CANCELADA'),
        [donations],
    );

    async function handleSubmit(event) {
        event.preventDefault();
        setError('');
        setMessage('');

        try {
            await api.createDestination({
                donation_id: Number(form.donation_id),
                institution_id: Number(form.institution_id),
                quantity_destined: Number(form.quantity_destined),
                destination_date: form.destination_date,
                observation: form.observation,
            });
            setForm(initialForm);
            setMessage('Destinação registrada com sucesso.');
            loadData();
        } catch (err) {
            setError(err.message);
        }
    }

    return (
        <div className="page-stack">
            <SectionTitle
                eyebrow="Fluxo operacional"
                title="Destinação"
                description="Associe uma doação disponível a uma instituição e registre a quantidade destinada."
            />

            <section className="card">
                <h3>Nova destinação</h3>
                <form className="form-grid" onSubmit={handleSubmit}>
                    <label className="field">
                        <span>Doação</span>
                        <select value={form.donation_id} onChange={(event) => setForm({ ...form, donation_id: event.target.value })}>
                            <option value="">Selecione uma doação</option>
                            {selectableDonations.map((donation) => (
                                <option key={donation.id} value={donation.id}>
                                    {donation.category} - {donation.quantity} {donation.unit} ({donation.status})
                                </option>
                            ))}
                        </select>
                    </label>
                    <label className="field">
                        <span>Instituição</span>
                        <select value={form.institution_id} onChange={(event) => setForm({ ...form, institution_id: event.target.value })}>
                            <option value="">Selecione uma instituição</option>
                            {institutions.map((institution) => (
                                <option key={institution.id} value={institution.id}>
                                    {institution.name}
                                </option>
                            ))}
                        </select>
                    </label>
                    <label className="field">
                        <span>Quantidade destinada</span>
                        <input type="number" min="0" step="0.01" placeholder="Ex.: 12" value={form.quantity_destined} onChange={(event) => setForm({ ...form, quantity_destined: event.target.value })} />
                    </label>
                    <label className="field">
                        <span>Data da entrega</span>
                        <input type="date" value={form.destination_date} onChange={(event) => setForm({ ...form, destination_date: event.target.value })} />
                    </label>
                    <label className="field field-full">
                        <span>Observação</span>
                        <input placeholder="Detalhes da entrega" value={form.observation} onChange={(event) => setForm({ ...form, observation: event.target.value })} />
                    </label>
                    <button className="button primary" type="submit">Registrar destinação</button>
                </form>
                {message ? <p className="success-box">{message}</p> : null}
                {error ? <p className="error-box">{error}</p> : null}
            </section>

            <section className="card">
                <h3>Últimas destinações</h3>
                <div className="table-list">
                    {destinations.map((destination) => {
                        const donation = donations.find((item) => item.id === destination.donation_id);
                        const institution = institutions.find((item) => item.id === destination.institution_id);

                        return (
                            <article className="list-row" key={destination.id}>
                                <div>
                                    <strong>{donation?.category || `Doação #${destination.donation_id}`}</strong>
                                    <p>{institution?.name || `Instituição #${destination.institution_id}`}</p>
                                    <small>
                                        {destination.quantity_destined} unidades · {destination.destination_date}
                                    </small>
                                </div>
                                <span className="status-chip status-destinada">Registrada</span>
                            </article>
                        );
                    })}
                    {!destinations.length ? <p className="empty-state">Nenhuma destinação registrada ainda.</p> : null}
                </div>
            </section>
        </div>
    );
}