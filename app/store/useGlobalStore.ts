import { create } from 'zustand';
import { persist, createJSONStorage } from 'zustand/middleware';
import AsyncStorage from '@react-native-async-storage/async-storage';
import { API_BASE_URL } from '../constants';

export interface GlobalState {
  nivel: number;
  pct: number;
  flujo: number;
  fuga: boolean;
  valvula: boolean;
  conectado: boolean;
  alertas: Array<{ id: string; tipo: string; titulo: string; mensaje: string; timestamp: string; leida: boolean }>;
  historial: Array<{ timestamp: string; nivel: number; flujo: number }>;
  consumo_hoy: number;
  consumo_semana: number;
  ultima_act: string;
  usuario: string | null;
  token: string | null;
  setToken: (token: string | null) => void;
  tinaco_actual: number;
  pantalla: string;
  setPantalla: (p: string) => void;
  prototipo: 'Nakuy Core' | 'NakuyAdvanced' | 'NakuySmart';
  modo_real: boolean;
  setModoReal: (modo: boolean) => void;
  notif_pendientes: number;
  historial_valvula: Array<{ accion: string; hora: string }>;
  historial_acciones: Array<{ id: string; accion: string; hora: string; usuario: string; icono: string }>;
  currentNotif: { titulo: string; mensaje: string; tipo: 'alerta' | 'fuga' | 'info' | 'accion'; visible: boolean } | null;
  showNotif: (titulo: string, mensaje: string, tipo: 'alerta' | 'fuga' | 'info' | 'accion') => void;
  hideNotif: () => void;

  // Actions
  setNivel: (nivel: number, pct: number, flujo: number, fuga: boolean) => void;
  toggleValvula: () => Promise<boolean>;
  fetchNivel: () => Promise<void>;
  fetchAlertas: () => Promise<void>;
  fetchHistorial: () => Promise<void>;
  fetchPrediccion: () => Promise<void>;
  pushNotif: (titulo: string, mensaje: string, tipo: 'alerta' | 'fuga' | 'info' | 'accion') => void;
  setPrototipo: (proto: GlobalState['prototipo']) => void;
  setUsuario: (user: string | null) => void;
  registrarAccion: (accion: string, icono?: string) => void;
  resetConsumos: () => void;
  toggleFuga: () => void;
  puede: (funcion: string) => boolean;
}

const API_TIMEOUT = 10000;

export const useGlobalStore = create<GlobalState>()(
  persist(
    (set, get) => ({
      nivel: 0,
      pct: 0,
      flujo: 0,
      fuga: false,
      valvula: false,
      conectado: false,
      alertas: [],
      historial: [],
      consumo_hoy: 0,
      consumo_semana: 0,
      ultima_act: '—',
      usuario: null,
      token: null,
      setToken: (token: string | null) => set({ token }),
      tinaco_actual: 0,
      pantalla: 'splash',
      historial_valvula: [],
      historial_acciones: [],
      currentNotif: null,

      showNotif: (titulo, mensaje, tipo) => set({ 
        currentNotif: { titulo, mensaje, tipo, visible: true } 
      }),
      hideNotif: () => set({ 
        currentNotif: get().currentNotif ? { ...get().currentNotif!, visible: false } : null 
      }),

      setPantalla: (p: string) => set({ pantalla: p }),
      prototipo: 'Nakuy Core',
      modo_real: false,
      setModoReal: (modo: boolean) => set({ modo_real: modo }),
      notif_pendientes: 0,

      setNivel: (nivel, pct, flujo, fuga) => set({ nivel, pct, flujo, fuga, conectado: true }),

      toggleValvula: async () => {
        const { valvula } = get();
        const endpoint = `/valvula/${valvula ? 'cerrar' : 'abrir'}`;
        try {
          const controller = new AbortController();
          const timeoutId = setTimeout(() => controller.abort(), API_TIMEOUT);
          const headers: Record<string, string> = {};
          const { token } = get();
          if (!token) {
            clearTimeout(timeoutId);
            return false;
          }
          headers['Authorization'] = `Bearer ${token}`;
          const res = await fetch(`${API_BASE_URL}${endpoint}`, {
            method: 'POST',
            headers,
            signal: controller.signal,
          });
          clearTimeout(timeoutId);
          if (!res.ok) throw new Error(`HTTP ${res.status}`);
          const data = await res.json();
          const abierta = data.abierta ?? !valvula;
          set({ valvula: abierta });
          
          // Registrar en historial local
          const hora = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' });
          const { historial_valvula } = get();
          const newAction = { accion: abierta ? 'Abierta' : 'Cerrada', hora };
          set({ historial_valvula: [newAction, ...historial_valvula].slice(0, 50) });
          
          // Trigger Notification (Parity with main.py)
          get().pushNotif('Válvula', `Válvula ${abierta ? 'abierta' : 'cerrada'} a las ${hora}`, 'accion');
          
          return abierta;
        } catch (e: any) {
          if (e.name === 'AbortError') {
            console.error('toggleValvula error: Timeout alcanzado (10s)');
          } else {
            console.error('toggleValvula error:', e);
          }
          return false;
        }
      },

      fetchNivel: async () => {
        try {
          const controller = new AbortController();
          const timeoutId = setTimeout(() => controller.abort(), API_TIMEOUT);
          const headers: Record<string, string> = {};
          const { token } = get();
          if (!token) {
            clearTimeout(timeoutId);
            return;
          }
          headers['Authorization'] = `Bearer ${token}`;
          const res = await fetch(`${API_BASE_URL}/nivel`, {
            headers,
            signal: controller.signal,
          });
          clearTimeout(timeoutId);
          if (!res.ok) throw new Error(`HTTP ${res.status}`);
          const d = await res.json();
          const nivel = Number(d.nivel_litros ?? 0);
          const pct = Number(d.porcentaje ?? 0);
          const flujo = Number(d.flujo_lpm ?? 0);
          const fuga = Boolean(d.fuga_detectada);

          // Detección de Fuga y Notificación
          if (fuga && !get().fuga && get().puede('alertas_fuga')) {
             const hora = new Date().toLocaleTimeString();
             get().pushNotif('Fuga detectada', `Se detectó una fuga a las ${hora}`, 'fuga');
          }

          get().setNivel(nivel, pct, flujo, fuga);
          const ts = (d.timestamp || '').slice(0, 19).replace('T', ' ');
          set({ ultima_act: `Act. ${ts}` });

          // Cálculo de consumo dinámico
          if (flujo > 0) {
            const incremental = flujo * 0.05; // Ajustado para polling de 3s
            set({ 
              consumo_hoy: get().consumo_hoy + incremental,
              consumo_semana: get().consumo_semana + incremental
            });
          }
        } catch (e: any) {
          if (e.name === 'AbortError') {
            console.error('fetchNivel error: Timeout alcanzado (10s)');
          } else {
            console.error('fetchNivel error:', e);
          }
          set({ conectado: false });
        }
      },

      fetchAlertas: async () => {
        try {
          const headers: Record<string, string> = {};
          const { token } = get();
          if (!token) return;
          headers['Authorization'] = `Bearer ${token}`;
          const res = await fetch(`${API_BASE_URL}/alertas`, { headers });
          if (!res.ok) throw new Error(`HTTP ${res.status}`);
          const data = await res.json();
          const mapped = data.map((a: any) => ({
            id: String(a.id),
            tipo: a.tipo || 'info',
            titulo: (a.tipo || 'Alerta').toUpperCase(),
            mensaje: a.mensaje,
            timestamp: a.timestamp,
            leida: false
          }));
          set({ alertas: mapped });
        } catch (e) {
          console.error('fetchAlertas error:', e);
        }
      },

      fetchHistorial: async () => {
        try {
          const headers: Record<string, string> = {};
          const { token } = get();
          if (!token) return;
          headers['Authorization'] = `Bearer ${token}`;
          const res = await fetch(`${API_BASE_URL}/mediciones/1`, { headers });
          if (!res.ok) throw new Error(`HTTP ${res.status}`);
          const data = await res.json();
          const mapped = data.map((h: any) => ({
            timestamp: h.timestamp,
            nivel: Number(h.nivel_litros ?? 0),
            flujo: Number(h.flujo_lpm ?? 0)
          }));
          set({ historial: mapped });
        } catch (e) {
          console.error('fetchHistorial error:', e);
        }
      },

      fetchPrediccion: async () => {
        try {
          const headers: Record<string, string> = {};
          const { token } = get();
          if (!token) return;
          headers['Authorization'] = `Bearer ${token}`;
          const res = await fetch(`${API_BASE_URL}/prediccion/1`, { headers });
          if (!res.ok) throw new Error(`HTTP ${res.status}`);
          const data = await res.json();
          // Actualizar consumos basados en predicción si se desea, o solo loguear
          if (data.consumo_dia) {
            set({ consumo_hoy: Number(data.consumo_dia) });
          }
        } catch (e) {
          console.error('fetchPrediccion error:', e);
        }
      },

      pushNotif: (titulo, mensaje, tipo) => {
        const id = Date.now().toString();
        const newAlerta = { id, tipo, titulo, mensaje, timestamp: new Date().toISOString(), leida: false };
        const alertas = get().alertas;
        alertas.unshift(newAlerta);
        set({ alertas: alertas.slice(0, 50), notif_pendientes: alertas.length });
        
        // Mostrar el banner visual
        get().showNotif(titulo, mensaje, tipo);
        
        // Auto-ocular después de 5 segundos (como en el original)
        setTimeout(() => {
          get().hideNotif();
        }, 5000);
      },

      setPrototipo: (proto) => set({ prototipo: proto }),

      setUsuario: (user) => set({ usuario: user }),

      registrarAccion: (accion, icono = 'flash') => {
        const id = Date.now().toString();
        const hora = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
        const newAccion = { id, accion, hora, usuario: get().usuario || 'Usuario', icono };
        const { historial_acciones } = get();
        set({ historial_acciones: [newAccion, ...historial_acciones].slice(0, 50) });
      },

      resetConsumos: () => set({ consumo_hoy: 0, consumo_semana: 0 }),
      
      toggleFuga: () => {
        const currentFuga = get().fuga;
        set({ fuga: !currentFuga });
        if (!currentFuga) {
          get().pushNotif('ALERTA DE FUGA', 'Se ha detectado un flujo anómalo en el sistema.', 'fuga');
        }
      },

      puede: (funcion: string) => {
        const { PROTOTYPES } = require('../constants');
        const proto = get().prototipo;
        return (PROTOTYPES[proto] as any)?.[funcion] ?? false;
      },
    }),
    { name: 'nakuy-global-state', storage: createJSONStorage(() => AsyncStorage) }
  )
);

// Polling moved to useEffect in components. Subscribe removed to avoid infinite loops.

