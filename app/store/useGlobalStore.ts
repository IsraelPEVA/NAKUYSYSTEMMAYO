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
  tinaco_actual: number;
pantalla: string;
  setPantalla: (p: string) => void;
  prototipo: 'Nakuy' | 'NakuyAdvanced' | 'NakuySmart';
  modo_real: boolean;
  notif_pendientes: number;

  // Actions
  setNivel: (nivel: number, pct: number, flujo: number, fuga: boolean) => void;
  toggleValvula: () => Promise<boolean>;
  fetchNivel: () => Promise<void>;
  pushNotif: (titulo: string, mensaje: string, tipo: 'alerta' | 'fuga' | 'info' | 'accion') => void;
  setPrototipo: (proto: GlobalState['prototipo']) => void;
  setUsuario: (user: string | null) => void;
  puede: (funcion: string) => boolean;
}

const API_TIMEOUT = 5000;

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
      tinaco_actual: 0,
pantalla: 'splash',

      setPantalla: (p: string) => set({ pantalla: p }),
      prototipo: 'Nakuy',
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
          const res = await fetch(`${API_BASE_URL}${endpoint}`, {
            method: 'POST',
            signal: controller.signal,
          });
          clearTimeout(timeoutId);
          if (!res.ok) throw new Error(`HTTP ${res.status}`);
          const data = await res.json();
          const abierta = data.abierta ?? !valvula;
          set({ valvula: abierta });
          return abierta;
        } catch (e) {
          console.error('toggleValvula error:', e);
          return false;
        }
      },

      fetchNivel: async () => {
        try {
          const controller = new AbortController();
          const timeoutId = setTimeout(() => controller.abort(), API_TIMEOUT);
          const res = await fetch(`${API_BASE_URL}/nivel`, {
            signal: controller.signal,
          });
          clearTimeout(timeoutId);
          if (!res.ok) throw new Error(`HTTP ${res.status}`);
          const d = await res.json();
          const nivel = Number(d.nivel_litros || 0);
          const pct = Number(d.porcentaje || 0);
          const flujo = Number(d.flujo_lpm || 0);
          const fuga = Boolean(d.fuga_detectada);
          get().setNivel(nivel, pct, flujo, fuga);
          const ts = (d.timestamp || '').slice(0, 19).replace('T', ' ');
          set({ ultima_act: `Act. ${ts}` });
        } catch (e) {
          console.error('fetchNivel error:', e);
          set({ conectado: false });
        }
      },

      pushNotif: (titulo, mensaje, tipo) => {
        const id = Date.now().toString();
        const newAlerta = { id, tipo, titulo, mensaje, timestamp: new Date().toISOString(), leida: false };
        const alertas = get().alertas;
        alertas.unshift(newAlerta);
        set({ alertas: alertas.slice(0, 50), notif_pendientes: alertas.length });
        // TODO: Expo notification
      },

      setPrototipo: (proto) => set({ prototipo: proto }),

      setUsuario: (user) => set({ usuario: user }),

      puede: (funcion: string) => {
        const prototipos = {
          Nakuy: { detectar_fugas: false, cerrar_suministro: false },
          NakuyAdvanced: { detectar_fugas: true, cerrar_suministro: false },
          NakuySmart: { detectar_fugas: true, cerrar_suministro: true },
        } as const;
        type PrototipoKey = keyof typeof prototipos;
        type FuncionKey = keyof (typeof prototipos)[PrototipoKey];
        return (prototipos[get().prototipo as PrototipoKey] as any)?.[funcion as FuncionKey] ?? false;
      },
    }),
{ name: 'nakuy-global-state', storage: createJSONStorage(() => AsyncStorage) }
  )
);

// Polling moved to useEffect in components. Subscribe removed to avoid infinite loops.

