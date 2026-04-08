import axios from 'axios';
import { API_BASE_URL } from '../constants';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 5000,
});

export const getNivel = () => api.get('/nivel').then(res => res.data).catch(() => null);

export const abrirValvula = () => api.post('/valvula/abrir').then(res => res.data).catch(() => null);

export const cerrarValvula = () => api.post('/valvula/cerrar').then(res => res.data).catch(() => null);

export const getAlertas = () => api.get('/alertas').then(res => res.data).catch(() => null);

export const simularDato = (nivel: number, flujo: number) => api.post('/simular', { nivel, flujo }).then(res => res.data).catch(() => null);

export const getPrediccion = (id = 1) => api.get(`/prediccion/${id}`).then(res => res.data).catch(() => null);

export const getHistorial = (id = 1) => api.get(`/mediciones/${id}`).then(res => res.data).catch(() => null);

export default api;
