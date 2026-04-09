# 🔄 Migración Completa: Flet (Python) → React Native (Expo)

## NakuySystem — Documentación de Migración

> Este documento detalla la migración completa del frontend de NakuySystem desde **Flet** (Python, carpeta `frontend/`) hacia **React Native con Expo Router** (TypeScript, carpeta `app/`).

---

## 1. Resumen Ejecutivo

| Aspecto | Flet (Antes) | React Native / Expo (Después) |
|---|---|---|
| **Lenguaje** | Python 3.11 | TypeScript |
| **Framework UI** | Flet (Flutter wrapper) | React Native + Expo SDK 54 |
| **Navegación** | Funciones manuales (`ir()`) | Expo Router (file-based routing) |
| **Estado global** | Diccionario Python (`e = {}`) | Zustand (store persistido con AsyncStorage) |
| **Estilo** | Helpers inline (`theme.py`) | NativeWind (TailwindCSS) + StyleSheet |
| **API HTTP** | `requests` (Python) | `fetch` nativo + `axios` |
| **Polling** | `threading.Thread` (daemon) | `setInterval` en `useEffect` |
| **Notificaciones** | Banner flotante manual (`ft.Container`) | Componente `PushBanner` con `Animated` |
| **Persistencia** | `usuarios.json` (archivo local) | `AsyncStorage` (Zustand persist) |
| **Gauge/SVG** | SVG generado en Python (`gauge.py`) | `AnimatedCircularProgress` (react-native-circular-progress) |
| **Permisos por prototipo** | `permisos.py` (diccionario) | `constants/index.ts` (objeto `PROTOTYPES`) |
| **Target** | Desktop (ventana 360×640) | Android/iOS nativo |

---

## 2. Estructura de Archivos — Mapeo Completo

### 2.1 Archivos raíz y configuración

| Flet (`frontend/`) | Expo (`app/`) | Notas |
|---|---|---|
| `main.py` | `app/_layout.tsx` | Orquestador → Root Layout con Stack |
| `requirements.txt` | `package.json` | `flet` → `expo`, `react-native`, `zustand`, etc. |
| `usuarios.json` | — | Reemplazado por `AsyncStorage` (persistencia del store Zustand) |
| — | `tsconfig.json` | Nuevo: configuración TypeScript |
| — | `app.json` | Nuevo: configuración de Expo |
| — | `eas.json` | Nuevo: configuración de EAS Build |
| — | `babel.config.js` | Nuevo: presets de Babel para Expo |
| — | `metro.config.cjs` | Nuevo: bundler Metro |
| — | `tailwind.config.js` | Nuevo: configuración NativeWind |
| — | `global.css` | Nuevo: archivo CSS base para NativeWind |

### 2.2 Módulos core

| Flet (`frontend/`) | Expo (`app/`) | Descripción de la migración |
|---|---|---|
| `theme.py` | `tailwind.config.js` + NativeWind classes | Los 20+ colores se mapearon a clases de TailwindCSS. Los helpers (`chip()`, `btn_glow()`, `card()`, etc.) se reemplazaron por componentes React (`GlassCard`, estilos inline). |
| `gauge.py` | `components/PremiumGauge.tsx` | El SVG dinámico del tinaco se reemplazó por `AnimatedCircularProgress` (indicador circular). |
| `permisos.py` | `constants/index.ts` | El diccionario `PERMISOS` + `INFO_PROTO` se consolidó en `PROTOTYPES`. La función `puede()` se migró al store Zustand y a `constants/index.ts`. |
| `api/api_client.py` | `utils/api.ts` + funciones en el store | Las funciones `get_nivel()`, `abrir_valvula()`, etc. se migraron a `axios` y también directamente al store con `fetch`. |

### 2.3 Pantallas

| Flet (`frontend/screens/`) | Expo (`app/app/`) | Estado |
|---|---|---|
| `splash.py` → `pantalla_splash()` | `(auth)/splash.tsx` | ✅ Migrado (simplificado) |
| `auth.py` → `pantalla_bienvenida()` | `(auth)/bienvenida.tsx` | ✅ Migrado |
| `auth.py` → `pantalla_login()` | `(auth)/login.tsx` | ✅ Migrado |
| `auth.py` → `pantalla_registro()` | `(auth)/registro.tsx` | ✅ Migrado |
| `prototipo.py` → `pantalla_seleccionar_prototipo()` | `prototipo.tsx` | ✅ Migrado |
| `main_screen.py` → `pantalla_main()` | `(tabs)/index.tsx` | ✅ Migrado |
| `detalles.py` → `pantalla_detalle_nivel()` | `detalle-nivel.tsx` | ✅ Migrado |
| `detalles.py` → `pantalla_detalle_flujo()` | `detalle-flujo.tsx` | ✅ Migrado |
| `detalles.py` → `pantalla_detalle_valvula()` | `detalle-valvula.tsx` | ✅ Migrado |
| `detalles.py` → `pantalla_ultima_fuga()` | `detalle-fuga.tsx` | ✅ Migrado |
| `tabs.py` → `pantalla_alertas()` | `(tabs)/alertas.tsx` | ✅ Migrado |
| `tabs.py` → `pantalla_historial()` | `(tabs)/historial.tsx` | ✅ Migrado |
| `tabs.py` → `pantalla_ajustes()` | `(tabs)/ajustes.tsx` | ✅ Migrado |
| `predictivo.py` → `pantalla_predictivo()` | `predictivo.tsx` | ✅ Migrado |
| — | `(tabs)/acciones.tsx` | 🆕 Nuevo: pestaña de acciones (no existía en Flet) |
| — | `(tabs)/simulacion.tsx` | 🆕 Nuevo: pestaña de simulación (extraída del dashboard de Flet) |

### 2.4 Componentes compartidos

| Flet (inline en `theme.py`) | Expo (`components/`) | Descripción |
|---|---|---|
| `chip()` | Estilos inline | Los chips se implementan directamente en JSX con clases NativeWind |
| `btn_glow()` / `btn_primario()` | `<TouchableOpacity>` con estilos | Los botones con glow se reemplazaron por `TouchableOpacity` con `shadow-*` de NativeWind |
| `card()` / `container_deco()` | `GlassCard.tsx` | Un solo componente glassmorphism reusable |
| `metrica_card()` | Inline en `(tabs)/index.tsx` | Las tarjetas de métricas se construyen directamente en el dashboard |
| `appbar_widget()` | Header inline en cada pantalla | Cada pantalla de detalle tiene su propio header con botón back |
| `bottom_nav_bar()` | `(tabs)/_layout.tsx` | La navegación inferior se maneja automáticamente por Expo Router con tab layout |
| Banner flotante (`push_notif`) | `PushBanner.tsx` | Componente independiente con `Animated` de React Native |
| SVG Gauge (`generar_gauge()`) | `PremiumGauge.tsx` | Gauge SVG → `AnimatedCircularProgress` circular |
| — | `utils/gauge.tsx` | Utilidad adicional para colores del gauge |

---

## 3. Migración del Estado Global

### 3.1 Flet: Diccionario `e` en `main.py`

```python
e = {
    "nivel": 0.0, "pct": 0.0, "flujo": 0.0,
    "fuga": False, "valvula": False, "conectado": False,
    "alertas": [], "historial": [],
    "consumo_hoy": 0.0, "consumo_semana": 0.0,
    "ultima_act": "—",
    "usuario": None, "tinacos": [], "tinaco_actual": 0,
    "pantalla": "splash",
    "historial_valvula": [],
    "notif_pendientes": 0,
    "historial_acciones": [],
    "prototipo": "Nakuy",
    "modo_real": False,
}
```

### 3.2 Expo: Zustand Store (`store/useGlobalStore.ts`)

```typescript
interface GlobalState {
  nivel: number;
  pct: number;
  flujo: number;
  fuga: boolean;
  valvula: boolean;
  conectado: boolean;
  alertas: Array<{...}>;
  historial: Array<{...}>;
  consumo_hoy: number;
  consumo_semana: number;
  ultima_act: string;
  usuario: string | null;
  tinaco_actual: number;
  pantalla: string;
  prototipo: 'Nakuy Core' | 'NakuyAdvanced' | 'NakuySmart';
  modo_real: boolean;
  notif_pendientes: number;
  historial_valvula: Array<{...}>;
  historial_acciones: Array<{...}>;
  currentNotif: {...} | null;  // 🆕 Nuevo en Expo
  
  // Actions (métodos)
  setNivel, toggleValvula, fetchNivel, fetchAlertas,
  fetchHistorial, fetchPrediccion, pushNotif, setPrototipo,
  setUsuario, registrarAccion, resetConsumos, toggleFuga, puede
}
```

### 3.3 Cambios clave en el estado

| Concepto | Flet | Expo |
|---|---|---|
| **Acceso al estado** | `e["nivel"]` | `useGlobalStore(state => state.nivel)` |
| **Mutación** | `e["nivel"] = 42` | `set({ nivel: 42 })` (inmutable) |
| **Persistencia** | No persiste (se pierde al cerrar) | `zustand/persist` + `AsyncStorage` (persiste entre sesiones) |
| **Acciones** | Funciones sueltas en `main.py` | Métodos dentro del store (`toggleValvula`, `fetchNivel`, etc.) |
| **Notificaciones** | `push_notif()` con banner manual | `pushNotif()` + `showNotif()`/`hideNotif()` con `PushBanner` component |
| **Nombre Nakuy** | `"Nakuy"` | `"Nakuy Core"` (renombrado para claridad) |

---

## 4. Migración de la Navegación

### 4.1 Flet: Navegación manual con `ir()`

```python
def ir(pantalla, **kwargs):
    e["pantalla"] = pantalla
    mapa = {
        "splash":                lambda: pantalla_splash(page, e, ir),
        "bienvenida":            lambda: pantalla_bienvenida(ir),
        "login":                 lambda: pantalla_login(page, users, e, ...),
        "registro":              lambda: pantalla_registro(page, users, e, ...),
        "seleccionar_prototipo": lambda: pantalla_seleccionar_prototipo(...),
        "main":                  lambda: pantalla_main(page, e, widgets, ...),
        "detalle_nivel":         lambda: pantalla_detalle_nivel(e, widgets, ir),
        ...
    }
    root.content = mapa[pantalla]()
```

### 4.2 Expo: File-based routing (Expo Router)

```
app/
├── _layout.tsx           ← Root Stack Navigator
├── index.tsx             ← Redirect
├── prototipo.tsx         ← Selección de prototipo
├── predictivo.tsx        ← Sistema predictivo
├── detalle-nivel.tsx     ← Detalle nivel
├── detalle-flujo.tsx     ← Detalle flujo
├── detalle-valvula.tsx   ← Detalle válvula
├── detalle-fuga.tsx      ← Detalle fuga
├── (auth)/
│   ├── _layout.tsx       ← Stack Auth
│   ├── splash.tsx
│   ├── bienvenida.tsx
│   ├── login.tsx
│   └── registro.tsx
└── (tabs)/
    ├── _layout.tsx       ← Tab Navigator (Bottom Bar)
    ├── index.tsx          ← Dashboard principal (Home)
    ├── alertas.tsx
    ├── historial.tsx
    ├── ajustes.tsx
    ├── acciones.tsx       ← 🆕
    └── simulacion.tsx     ← 🆕
```

### 4.3 Equivalencias de navegación

| Flet | Expo Router |
|---|---|
| `ir("splash")` | `router.push('/(auth)/splash')` |
| `ir("bienvenida")` | `router.push('/(auth)/bienvenida')` |
| `ir("login")` | `router.push('/(auth)/login')` |
| `ir("registro")` | `router.push('/(auth)/registro')` |
| `ir("seleccionar_prototipo")` | `router.push('/prototipo')` |
| `ir("main")` | `router.replace('/(tabs)')` |
| `ir("detalle_nivel")` | `router.push('/detalle-nivel')` |
| `ir("detalle_flujo")` | `router.push('/detalle-flujo')` |
| `ir("detalle_valvula")` | `router.push('/detalle-valvula')` |
| `ir("ultima_fuga")` | `router.push('/detalle-fuga')` |
| `ir("alertas")` | Tab automático vía `(tabs)/alertas.tsx` |
| `ir("historial")` | Tab automático vía `(tabs)/historial.tsx` |
| `ir("ajustes")` | Tab automático vía `(tabs)/ajustes.tsx` |
| `ir("predictivo")` | `router.push('/predictivo')` |

---

## 5. Migración del API Client

### 5.1 Flet: `api/api_client.py`

```python
BASE_URL = "http://192.168.1.254:8080/api"
TIMEOUT = 5

def _get(path):
    r = requests.get(f"{BASE_URL}{path}", timeout=TIMEOUT)
    return r.json() if r.status_code == 200 else None

# Endpoints
def get_nivel():         return _get("/nivel")
def abrir_valvula():     return _post("/valvula/abrir")
def cerrar_valvula():    return _post("/valvula/cerrar")
def get_alertas():       return _get("/alertas")
def get_historial(id=1): return _get(f"/mediciones/{id}")
def get_prediccion(id):  return _get(f"/prediccion/{id}")
def simular_dato(...):   return _post("/simular", {...})
```

### 5.2 Expo: `utils/api.ts` (Axios wrapper)

```typescript
const api = axios.create({
  baseURL: 'http://192.168.1.66:8080/api',
  timeout: 5000,
});

export const getNivel = () => api.get('/nivel').then(res => res.data).catch(() => null);
export const abrirValvula = () => api.post('/valvula/abrir')...;
export const cerrarValvula = () => api.post('/valvula/cerrar')...;
export const getAlertas = () => api.get('/alertas')...;
export const getPrediccion = (id = 1) => api.get(`/prediccion/${id}`)...;
export const getHistorial = (id = 1) => api.get(`/mediciones/${id}`)...;
export const simularDato = (nivel, flujo) => api.post('/simular', { nivel, flujo })...;
```

### 5.3 Expo: Funciones en el Store (fetch nativo con AbortController)

Además del wrapper `api.ts`, el store Zustand tiene sus propias funciones `fetch` con manejo de timeout usando `AbortController`:

```typescript
fetchNivel: async () => {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), 10000);
  const res = await fetch(`${API_BASE_URL}/nivel`, { signal: controller.signal });
  // ... procesar datos, detectar fugas, calcular consumo
},
toggleValvula: async () => {
  // POST con AbortController y timeout de 10s
},
```

> [!NOTE]
> La IP del backend cambió de `192.168.1.254` (Flet) a `192.168.1.66` (Expo). Esto se debe actualizar según la red actual del Orange Pi.

---

## 6. Migración del Sistema de Permisos

### 6.1 Flet: `permisos.py`

```python
PERMISOS = {
    "Nakuy":         { "medir_nivel": True,  "detectar_fugas": False, "cerrar_suministro": False, ... },
    "NakuyAdvanced": { "medir_nivel": True,  "detectar_fugas": False, "cerrar_suministro": True,  ... },
    "NakuySmart":    { "medir_nivel": True,  "detectar_fugas": True,  "cerrar_suministro": True,  ... },
}

def puede(e, funcion):
    proto = e.get("prototipo", "Nakuy")
    return PERMISOS.get(proto, {}).get(funcion, False)
```

### 6.2 Expo: `constants/index.ts`

```typescript
export const PROTOTYPES = {
  'Nakuy Core':      { medir_nivel: true, detectar_fugas: false, cerrar_suministro: false, color: '#29b6f6', emoji: '💧', ... },
  'NakuyAdvanced':   { medir_nivel: true, detectar_fugas: false, cerrar_suministro: true,  color: '#1a6fd4', emoji: '⚡', ... },
  'NakuySmart':      { medir_nivel: true, detectar_fugas: true,  cerrar_suministro: true,  color: '#00e5ff', emoji: '🧠', ... },
};

// Función de verificación
export const puede = (prototipo, funcion) => PROTOTYPES[prototipo][funcion] ?? false;
```

> [!IMPORTANT]
> En Expo, el prototipo base se renombró de `"Nakuy"` → `"Nakuy Core"` y se añadieron propiedades visuales (`color`, `emoji`, `desc`) directamente al objeto `PROTOTYPES`, consolidando lo que en Flet estaba separado entre `PERMISOS` y `INFO_PROTO`.

---

## 7. Migración del Polling (Datos en Tiempo Real)

### 7.1 Flet: Thread daemon

```python
def polling():
    nv_ant = None
    while True:
        d = get_nivel()
        if d:
            # Actualizar estado, detectar fugas, calcular consumo
            if nv_ant is not None and nv < nv_ant:
                diff = nv_ant - nv
                e["consumo_hoy"] += diff
        al = get_alertas()
        hi = get_historial(1)
        page.update()
        time.sleep(3)

threading.Thread(target=polling, daemon=True).start()
```

### 7.2 Expo: `useEffect` + `setInterval`

```typescript
// En app/_layout.tsx
useEffect(() => {
  const interval = setInterval(fetchNivel, 3000);
  return () => clearInterval(interval);
}, [fetchNivel]);
```

> [!NOTE]
> **Diferencia clave**: En Flet el polling traía nivel + alertas + historial cada 3 segundos. En Expo solo se hace polling del nivel (`fetchNivel`). Las alertas y el historial se traen bajo demanda cuando se navega a sus pantallas respectivas.

---

## 8. Migración del Gauge Visual

### 8.1 Flet: SVG generado dinámicamente (`gauge.py`)

El gauge en Flet era un **SVG complejo** que representaba un tinaco cilíndrico con:
- Cuerpo del tinaco con bordes redondeados
- Agua con efecto de olas (wave path)
- Segunda ola más tenue (efecto de profundidad)
- Burbujas decorativas dentro del agua
- Marcas de nivel (25%, 50%, 75%)
- Tapa elíptica superior
- Tubo/válvula superior
- Base del tinaco
- Texto de porcentaje y litros
- Indicador de nivel lateral (barra lateral)
- Colores dinámicos según nivel (rojo < 20%, naranja < 50%, cyan >= 50%)

```python
def generar_gauge(pct, nivel, cap=1000.0, size=180):
    # Genera un archivo SVG temporal y lo muestra como ft.Image
    svg = f'''<svg ...>...</svg>'''
    with open(_gauge_file, "w") as f: f.write(svg)
    return _gauge_file
```

### 8.2 Expo: `AnimatedCircularProgress` (`PremiumGauge.tsx`)

El gauge se simplificó a un **indicador circular animado**:

```tsx
<AnimatedCircularProgress
  size={220}
  width={15}
  fill={pct}
  tintColor={getTintColor(pct)}
  backgroundColor="#1a1a1a"
  rotation={0}
  lineCap="round"
>
  {(fill) => (
    <View>
      <Text>{nivel.toFixed(0)}L</Text>
      <Text>{Math.round(fill)}%</Text>
    </View>
  )}
</AnimatedCircularProgress>
```

> [!TIP]
> Si en el futuro se desea recuperar la representación visual del tinaco cilíndrico, se podría usar `react-native-svg` para crear un componente SVG equivalente al original de Flet.

---

## 9. Migración de la Paleta de Colores

### 9.1 Flet: Constantes en `theme.py`

```python
AZUL        = "#1a8cff"
FONDO       = "#0d0d0d"
BLANCO      = "#e8f4fd"
ROJO        = "#ff3d57"
VERDE       = "#00e676"
TURQUESA    = "#00e5ff"
NARANJA     = "#ff9800"
GRIS        = "#7a8ba0"
PANEL       = "#111c28"
# ... 15+ colores más
```

### 9.2 Expo: `tailwind.config.js`

```javascript
module.exports = {
  theme: {
    extend: {
      colors: {
        fondo:     '#0d0d0d',
        surface:   '#111c28',
        primary:   '#00e5ff',
        secondary: '#3730a3',
        verde:     '#10b981',
        rojo:      '#ff3d57',
        // ...
      }
    }
  }
}
```

> [!NOTE]
> Algunos colores cambiaron ligeramente durante la migración:
> - `VERDE (#00e676)` → `verde (#10b981)` — verde más suave (Emerald)
> - `AZUL (#1a8cff)` no tiene equivalente directo, se usa `primary (#00e5ff)` como color principal
> - `PANEL (#111c28)` → `surface (#111c28)` — mismo valor, nombre diferente

---

## 10. Migración de las Notificaciones Push

### 10.1 Flet: Banner flotante manual

```python
def push_notif(titulo, mensaje, color=ROJO, tipo="alerta"):
    # 1. Agregar a lista de alertas
    e["alertas"].insert(0, {...})
    # 2. Construir UI del banner (ft.Container con ft.Row)
    banner_content = ft.Container(
        content=ft.Row([emoji_container, column_content, chevron]),
        bgcolor=bg, border_radius=16, ...
    )
    # 3. Mostrar por 4.5 segundos y ocultar con threading
    threading.Thread(target=_ocultar_banner, daemon=True).start()
```

### 10.2 Expo: Componente `PushBanner`

```tsx
// components/PushBanner.tsx
export const PushBanner = () => {
    const { currentNotif, hideNotif } = useGlobalStore();
    // Animated.spring para entrada, Animated.timing para salida
    // Auto-oculta después de 5 segundos (configurado en el store)
};
```

El flujo en Expo es:
1. `pushNotif()` → agrega alerta + llama `showNotif()`
2. `showNotif()` → setea `currentNotif` con `visible: true`
3. `PushBanner` → detecta el cambio y anima la entrada (spring)
4. `setTimeout(5000)` → llama `hideNotif()` → anima la salida

---

## 11. Nuevas Pantallas en Expo (No existían en Flet)

| Pantalla | Archivo | Descripción |
|---|---|---|
| **Acciones** | `(tabs)/acciones.tsx` | Pestaña dedicada para las acciones del usuario (en Flet esto era parte de la pestaña "Historial") |
| **Simulación** | `(tabs)/simulacion.tsx` | Pestaña dedicada para el modo demo/simulación (en Flet era una sección dentro del dashboard main) |

---

## 12. Dependencias — Comparativa

### Flet (`requirements.txt`)
```
flet
requests
```

### Expo (`package.json` — principales)
```json
{
  "expo": "~54.0.0",
  "react": "19.1.0",
  "react-native": "0.81.5",
  "expo-router": "~6.0.23",
  "zustand": "^5.0.12",
  "axios": "^1.7.2",
  "nativewind": "4.2.3",
  "tailwindcss": "^3.4.19",
  "react-native-svg": "15.12.1",
  "react-native-circular-progress": "^1.4.0",
  "react-native-reanimated": "~4.1.1",
  "react-native-safe-area-context": "~5.6.2",
  "react-native-screens": "~4.16.0",
  "@expo/vector-icons": "^15.1.1",
  "@react-native-async-storage/async-storage": "2.2.0"
}
```

---

## 13. Elementos Pendientes / Diferencias Funcionales

> [!WARNING]
> Los siguientes elementos existen en Flet pero tienen implementación parcial o diferente en Expo:

### 13.1 Funcionalidad parcialmente migrada

| Feature | Estado en Flet | Estado en Expo | Detalle |
|---|---|---|---|
| **Cálculo de consumo** | Basado en diferencia de niveles consecutivos (`nv_ant - nv`) | Basado en flujo × tiempo (`flujo * 0.05`) | El método de cálculo cambió. En Flet era más preciso al comparar lecturas; en Expo es una estimación basada en flujo. |
| **Historial de acciones** | Incluye `tipo`, `titulo`, `detalle`, `timestamp`, `hora`, `color`, `prioridad` | Solo incluye `accion`, `hora`, `usuario`, `icono` | Se perdieron campos como `prioridad` y `detalle`. El filtro por importancia de Flet no tiene equivalente. |
| **Filtros del historial** | 3 filtros: Más reciente, Más antigua, Importancia | Sin filtros implementados | Falta migrar los chips de filtro del historial de acciones. |
| **Switch ON/OFF (splash)** | Switch para modo Real vs Simulación en la splash | Existe `modo_real` en el store, pero no está expuesto en la UI de splash | El toggle visual no fue implementado en la splash de Expo. |
| **Animación de emparejamiento** | Animación paso a paso al seleccionar prototipo (modo SIM y modo REAL con reintentos) | Selección directa sin animación | La animación cosmética y la verificación de conexión real al seleccionar prototipo no fueron implementadas. |
| **Receptor en tiempo real** | Panel dedicado en el dashboard con métricas (señal, refresco, calidad, nivel) | No existe como sección independiente | Solo NakuySmart lo mostraba. |
| **Modo demo en dashboard** | Botones "Simular", "Reiniciar", "Simular Fuga" dentro del dashboard | Se movió a una pestaña separada `(tabs)/simulacion.tsx` | Diferente UX: de sección inline a pestaña completa. |
| **Detalle de fuga** | Panel con historial de fugas anteriores (últimas 5) + acciones recomendadas + estado "Sin fugas" | Solo muestra la alerta actual sin historial | Falta migrar el historial de fugas y el estado positivo "Sin fugas detectadas". |
| **Alertas — resumen** | Resumen con contadores (Total, Fugas, Acciones) arriba de la lista | Lista simple sin resumen | Falta migrar la tarjeta de resumen con contadores. |
| **Alertas — limpiar** | Botón papelera para limpiar todas las alertas | No existe | Falta implementar el botón de limpiar. |
| **Tema visual por prototipo** | El header, bordes y colores del dashboard cambian según el prototipo seleccionado (Nakuy=azul claro, Advanced=azul oscuro, Smart=turquesa) | Colores estáticos | El dashboard no cambia su esquema de color según el prototipo. |
| **Secciones bloqueadas** | Tarjetas "No disponible en este prototipo" con sugerencia de upgrade | Se ocultan las secciones no disponibles | En Flet se mostraba un placeholder; en Expo simplemente no se renderea la sección. |

### 13.2 Elementos completamente ausentes en Expo

| Feature | Descripción |
|---|---|
| **Banner push con threading** | En Flet el banner se superponía usando `ft.Stack`; en Expo se implementó con `PushBanner` pero con diferente posicionamiento. |
| **Snackbar secundario** | Flet tenía un `ft.SnackBar` además del banner push para mensajes secundarios. Expo solo tiene el `PushBanner`. |
| **Registrar acción con `prioridad`** | La función `registrar_accion()` de Flet asignaba prioridad (0-9) por tipo. En Expo se registra sin prioridad. |
| **Ajustes — info de hardware** | En Flet se mostraba "Radar 60 GHz HLK-LD6001A", "FPGA Tang Nano 9K · RISC-V", "Solar + LiFePO4 · 5 días". Verificar si esto se incluyó en Expo. |

---

## 14. Diagrama de Arquitectura Comparativo

### Flet

```mermaid
graph TB
    subgraph "Frontend (Flet/Python)"
        MAIN["main.py<br/>Orquestador"] --> STATE["dict e = {...}<br/>Estado global"]
        MAIN --> POLLING["threading.Thread<br/>Polling 3s"]
        MAIN --> NAV["ir(pantalla)<br/>Navegación manual"]
        
        NAV --> SPLASH["splash.py"]
        NAV --> AUTH["auth.py<br/>bienvenida / login / registro"]
        NAV --> PROTO["prototipo.py"]
        NAV --> DASHBOARD["main_screen.py"]
        NAV --> DETALLES["detalles.py<br/>nivel / flujo / válvula / fuga"]
        NAV --> TABS["tabs.py<br/>alertas / historial / ajustes"]
        NAV --> PRED["predictivo.py"]
        
        POLLING --> API["api_client.py<br/>requests"]
    end
    
    API --> BACKEND["Backend Rust<br/>:8080/api"]
```

### Expo / React Native

```mermaid
graph TB
    subgraph "App (React Native/Expo)"
        LAYOUT["_layout.tsx<br/>Root Layout + Polling"] --> STORE["Zustand Store<br/>useGlobalStore.ts"]
        LAYOUT --> BANNER["PushBanner.tsx<br/>Notificaciones"]
        
        LAYOUT --> AUTH_GROUP["(auth)/<br/>splash / bienvenida / login / registro"]
        LAYOUT --> TABS_GROUP["(tabs)/<br/>index / alertas / historial / ajustes / acciones / simulación"]
        LAYOUT --> SCREENS["Screens<br/>prototipo / predictivo / detalle-*"]
        
        STORE --> FETCH["fetch + AbortController<br/>API calls integradas"]
        STORE --> PERSIST["AsyncStorage<br/>Persistencia"]
        
        TABS_GROUP --> COMP["Componentes<br/>GlassCard / PremiumGauge"]
    end
    
    FETCH --> BACKEND["Backend Rust<br/>:8080/api"]
```

---

## 15. Comandos para Ejecutar

### Flet (frontend)

```bash
cd frontend/
py -3.11 main.py
```

### Expo (app)

```bash
cd app/
npm install              # Instalar dependencias
npx expo start           # Iniciar servidor de desarrollo
npx expo start --android # Abrir en emulador Android
npx expo start --ios     # Abrir en simulador iOS
eas build --platform android --profile preview  # Build APK
```

---

## 16. Resumen de la Migración

```
┌──────────────────────────────────────────────────────────────┐
│                    MIGRACIÓN COMPLETADA                       │
│                                                              │
│  ✅ 13 pantallas migradas (de 13 originales)                 │
│  ✅ 2 pantallas nuevas añadidas (acciones, simulación)       │
│  ✅ Estado global → Zustand con persistencia                 │
│  ✅ Navegación → Expo Router (file-based)                    │
│  ✅ API Client → axios + fetch nativo                        │
│  ✅ Permisos → PROTOTYPES en constants                       │
│  ✅ Polling → useEffect + setInterval                        │
│  ✅ Notificaciones → PushBanner con Animated                 │
│  ✅ Gauge → AnimatedCircularProgress                         │
│  ✅ Estilos → NativeWind (TailwindCSS)                       │
│                                                              │
│  ⚠️ 10+ diferencias funcionales documentadas                │
│  ⚠️ Cálculo de consumo usa método diferente                 │
│  ⚠️ Historial de acciones perdió campos                     │
│  ⚠️ Temas dinámicos por prototipo no migrados               │
└──────────────────────────────────────────────────────────────┘
```
