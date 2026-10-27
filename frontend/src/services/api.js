const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

async function request(path, options = {}) {
    const response = await fetch(`${API_URL}${path}`, {
        headers: {
            'Content-Type': 'application/json',
            ...(options.headers || {}),
        },
        ...options,
    });

    if (!response.ok) {
        let message = 'Erro na requisição';
        try {
            const errorBody = await response.json();
            message = errorBody.detail || message;
        } catch (error) {
            message = response.statusText || message;
        }
        throw new Error(message);
    }

    if (response.status === 204) {
        return null;
    }

    return response.json();
}

export const api = {
    getDonations: () => request('/donations'),
    getDonation: (id) => request(`/donations/${id}`),
    createDonation: (payload) => request('/donations', { method: 'POST', body: JSON.stringify(payload) }),
    updateDonation: (id, payload) => request(`/donations/${id}`, { method: 'PUT', body: JSON.stringify(payload) }),
    deleteDonation: (id) => request(`/donations/${id}`, { method: 'DELETE' }),
    getInstitutions: () => request('/institutions'),
    getInstitution: (id) => request(`/institutions/${id}`),
    createInstitution: (payload) => request('/institutions', { method: 'POST', body: JSON.stringify(payload) }),
    updateInstitution: (id, payload) => request(`/institutions/${id}`, { method: 'PUT', body: JSON.stringify(payload) }),
    deleteInstitution: (id) => request(`/institutions/${id}`, { method: 'DELETE' }),
    getDestinations: () => request('/destinations'),
    createDestination: (payload) => request('/destinations', { method: 'POST', body: JSON.stringify(payload) }),
    getDashboardMetrics: () => request('/dashboard/metrics'),
};
