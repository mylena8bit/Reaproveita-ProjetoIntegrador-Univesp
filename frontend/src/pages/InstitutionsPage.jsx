import { useEffect, useState } from 'react';
import SectionTitle from '../components/SectionTitle';
import { api } from '../services/api';

const initialForm = {
    name: '',
    description: '',
    address: '',
    phone: '',
    email: '',
};

export default function InstitutionsPage() {
    const [institutions, setInstitutions] = useState([]);
    const [form, setForm] = useState(initialForm);
    const [message, setMessage] = useState('');
    const [error, setError] = useState('');

    const loadInstitutions = () => {
        api.getInstitutions()
            .then(setInstitutions)
            .catch((err) => setError(err.message));
    };

    useEffect(() => {
        loadInstitutions();
    }, []);

    async function handleSubmit(event) {
        event.preventDefault();
        setError('');
        setMessage('');

        try {
            await api.createInstitution(form);
            setForm(initialForm);
            setMessage('Instituição cadastrada com sucesso.');
            loadInstitutions();
        } catch (err) {
            setError(err.message);
        }
    }

    return (
        <div className="page-stack">
            <SectionTitle
                eyebrow="Cadastro de rede"
                title="Instituições"
                description="Registre entidades aptas a receber as doações e mantenha os dados básicos atualizados."
            />

            <section className="card">
                <h3>Nova instituição</h3>
                <form className="form-grid" onSubmit={handleSubmit}>
                    <label className="field">
                        <span>Nome</span>
                        <input placeholder="Ex.: Banco de Alimentos Centro" value={form.name} onChange={(event) => setForm({ ...form, name: event.target.value })} />
                    </label>
                    <label className="field">
                        <span>Telefone</span>
                        <input placeholder="Ex.: 11999990000" value={form.phone} onChange={(event) => setForm({ ...form, phone: event.target.value })} />
                    </label>
                    <label className="field field-full">
                        <span>Descrição</span>
                        <input placeholder="Descreva a instituição" value={form.description} onChange={(event) => setForm({ ...form, description: event.target.value })} />
                    </label>
                    <label className="field field-full">
                        <span>Endereço</span>
                        <input placeholder="Rua, número, bairro" value={form.address} onChange={(event) => setForm({ ...form, address: event.target.value })} />
                    </label>
                    <label className="field field-full">
                        <span>Email</span>
                        <input type="email" placeholder="contato@instituicao.org" value={form.email} onChange={(event) => setForm({ ...form, email: event.target.value })} />
                    </label>
                    <button className="button primary" type="submit">Salvar instituição</button>
                </form>
                {message ? <p className="success-box">{message}</p> : null}
                {error ? <p className="error-box">{error}</p> : null}
            </section>

            <section className="card">
                <h3>Lista de instituições</h3>
                <div className="table-list">
                    {institutions.map((institution) => (
                        <article className="list-row" key={institution.id}>
                            <div>
                                <strong>{institution.name}</strong>
                                <p>{institution.description}</p>
                                <small>{institution.address} · {institution.phone} · {institution.email}</small>
                            </div>
                        </article>
                    ))}
                    {!institutions.length ? <p className="empty-state">Nenhuma instituição cadastrada ainda.</p> : null}
                </div>
            </section>
        </div>
    );
}