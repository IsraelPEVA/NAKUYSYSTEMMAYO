export const API_BASE_URL = 'http://192.168.170.188:8080/api';
export const TIMEOUT = 10 * 1000;

export const PROTOTYPES = {
  'Nakuy Core': {
    medir_nivel: true,
    medir_flujo: true,
    enviar_señal: true,
    ver_historial: true,
    modo_demo: true,
    detectar_fugas: false,
    cerrar_suministro: false,
    tiempo_real: false,
    alertas_fuga: false,
    color: '#29b6f6',
    emoji: '💧',
    desc: 'Control básico de nivel y flujo',
  },
  'NakuyAdvanced': {
    medir_nivel: true,
    medir_flujo: true,
    enviar_señal: true,
    ver_historial: true,
    modo_demo: true,
    detectar_fugas: false,
    cerrar_suministro: true,
    tiempo_real: false,
    alertas_fuga: false,
    color: '#1a6fd4',
    emoji: '⚡',
    desc: 'Control avanzado con cierre automático',
  },
  'NakuySmart': {
    medir_nivel: true,
    medir_flujo: true,
    enviar_señal: true,
    ver_historial: true,
    modo_demo: true,
    detectar_fugas: true,
    cerrar_suministro: true,
    tiempo_real: true,
    alertas_fuga: true,
    color: '#00e5ff',
    emoji: '🧠',
    desc: 'Sistema inteligente con detección de fugas',
  },
} as const;

export const puede = (prototipo: keyof typeof PROTOTYPES, funcion: keyof typeof PROTOTYPES['Nakuy Core']): boolean => {
  return (PROTOTYPES[prototipo][funcion] as boolean) ?? false;
};
