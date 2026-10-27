import { Route, Routes } from 'react-router-dom';
import HomePage from './pages/HomePage';
import DonationsPage from './pages/DonationsPage';
import InstitutionsPage from './pages/InstitutionsPage';
import DestinationsPage from './pages/DestinationsPage';
import DashboardPage from './pages/DashboardPage';
import Navbar from './components/Navbar';
import Footer from './components/Footer';

function Layout({ children }) {
    return (
        <div className="app-shell">
            <Navbar />
            <main className="container">{children}</main>
            <Footer />
        </div>
    );
}

export default function App() {
    return (
        <Layout>
            <Routes>
                <Route path="/" element={<HomePage />} />
                <Route path="/donations" element={<DonationsPage />} />
                <Route path="/institutions" element={<InstitutionsPage />} />
                <Route path="/destinations" element={<DestinationsPage />} />
                <Route path="/dashboard" element={<DashboardPage />} />
            </Routes>
        </Layout>
    );
}