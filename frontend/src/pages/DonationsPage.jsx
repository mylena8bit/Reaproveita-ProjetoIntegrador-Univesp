import { useEffect, useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import SectionTitle from '../components/SectionTitle';
import { api } from '../services/api';

const initialForm = {
    category: '',
    description: '',
    quantity: '',
    unit: '',
    expiration_date: '',
    location: '',
    status: 'DISPONIVEL',
};

export default function DonationsPage() {
    const [donations, setDonations] = useState([]);
    const [form, setForm] = useState(initialForm);
    const [statusDrafts, setStatusDrafts] = useState({});
    const [message, setMessage] = useState('');
    const [error, setError] = useState('');

    const loadDonations = () => {
        api.getDonations()
            .then((data) => {
                setDonations(data);
                setStatusDrafts(
                    data.reduce((accumulator, donation) => {
                        accumulator[donation.id] = donation.status;
                        return accumulator;
                    }, {}),
                );
            })
            .catch((err) => setError(err.message));
    };

    useEffect(() => {
        loadDonations();
    }, []);

    const availableCount = useMemo(
        () => donations.filter((donation) => donation.status === 'DISPONIVEL').length,
        [donations],
    );

    async function handleSubmit(event) {
        event.preventDefault();
        setError('');
        setMessage('');

        try {
            await api.createDonation({
                ...form,
                quantity: Number(form.quantity),
            });
            setForm(initialForm);
            setMessage('Doação cadastrada com sucesso.');
            loadDonations();
        } catch (err) {
            setError(err.message);
        }
    }

    async function saveStatus(donationId) {
        try {
            await api.updateDonation(donationId, { status: statusDrafts[donationId] });
            setMessage('Status atualizado.');
            loadDonations();
        } catch (err) {
            setError(err.message);
        }
    }

    async function deleteDonation(donationId) {
        if (!window.confirm('Excluir esta doação?')) {
            return;
        }
        try {
            await api.deleteDonation(donationId);
            setMessage('Doação excluída.');
            loadDonations();
        } catch (err) {
            setError(err.message);
        }
    }

    return (
        <div className="page-stack">
            <SectionTitle
                eyebrow="Operação"
                title="Doações"
                description="Cadastre excedentes, acompanhe o status e encaminhe os itens para destinação."
            />

            <section className="card">
                <div className="list-header">
                    <h3>Nova doação</h3>
                    <span className="status-summary">{availableCount} disponíveis</span>
                </div>
                <form className="form-grid" onSubmit={handleSubmit}>
                    <label className="field">
                        <span>Categoria</span>
                        <input placeholder="Ex.: Frutas" value={form.category} onChange={(event) => setForm({ ...form, category: event.target.value })} />
                    </label>
                    <label className="field">
                        <span>Quantidade</span>
                        <input type="number" step="0.01" min="0" placeholder="Ex.: 25" value={form.quantity} onChange={(event) => setForm({ ...form, quantity: event.target.value })} />
                    </label>
                    <label className="field">
                        <span>Unidade</span>
                        <input placeholder="Ex.: kg, un, caixa" value={form.unit} onChange={(event) => setForm({ ...form, unit: event.target.value })} />
                    </label>
                    <label className="field">
                        <span>Data de validade</span>
                        <input type="date" value={form.expiration_date} onChange={(event) => setForm({ ...form, expiration_date: event.target.value })} />
                    </label>
                    <label className="field field-full">
                        <span>Descrição</span>
                        <input placeholder="Descreva o excedente" value={form.description} onChange={(event) => setForm({ ...form, description: event.target.value })} />
                    </label>
                    <label className="field">
                        <span>Localização</span>
                        <input placeholder="Onde está disponível" value={form.location} onChange={(event) => setForm({ ...form, location: event.target.value })} />
                    </label>
                    <label className="field">
                        <span>Status</span>
                        <select value={form.status} onChange={(event) => setForm({ ...form, status: event.target.value })}>
                            <option value="DISPONIVEL">DISPONIVEL</option>
                            <option value="DESTINADA">DESTINADA</option>
                            <option value="CONCLUIDA">CONCLUIDA</option>
                            <option value="CANCELADA">CANCELADA</option>
                        </select>
                    </label>
                    <button className="button primary" type="submit">Salvar doação</button>
                </form>
                {message ? <p className="success-box">{message}</p> : null}
                {error ? <p className="error-box">{error}</p> : null}
            </section>

            <section className="card">
                <div className="list-header">
                    <h3>Lista de doações</h3>
                    <Link className="button link-button" to="/destinations">Registrar destinação</Link>
                </div>
                <div className="table-list">
                    {donations.map((donation) => (
                        <article className="list-row" key={donation.id}>
                            <div>
                                <strong>{donation.category}</strong>
                                <p>{donation.description}</p>
                                <small>
                                    {donation.quantity} {donation.unit} · Vencimento {donation.expiration_date} · {donation.location}
                                </small>
                            </div>
                            <div className="row-actions">
                                <span className={`status-chip status-${donation.status.toLowerCase()}`}>{donation.status}</span>
                                <select value={statusDrafts[donation.id] || donation.status} onChange={(event) => setStatusDrafts({ ...statusDrafts, [donation.id]: event.target.value })}>
                                    <option value="DISPONIVEL">DISPONIVEL</option>
                                    <option value="DESTINADA">DESTINADA</option>
                                    <option value="CONCLUIDA">CONCLUIDA</option>
                                    <option value="CANCELADA">CANCELADA</option>
                                </select>
                                <button className="button secondary" type="button" onClick={() => saveStatus(donation.id)}>Atualizar</button>
                                <button className="button danger" type="button" onClick={() => deleteDonation(donation.id)}>Excluir</button>
                            </div>
                        </article>
                    ))}
                    {!donations.length ? <p className="empty-state">Nenhuma doação cadastrada ainda.</p> : null}
                </div>
            </section>
        </div>
    );
}