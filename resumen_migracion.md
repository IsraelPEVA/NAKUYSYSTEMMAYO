# Resumen de Migración: Flet → React Expo

Este documento detalla las funcionalidades, pantallas y lógica que aún no han sido migradas de la carpeta `frontend` (Flet) a la carpeta `app` (React Expo).

## 1. Pantallas Faltantes

### Autenticación y Onboarding
- **Registro (`registro.tsx`):** Actualmente solo existe el login. Falta la pantalla para dar de alta nuevos usuarios.
- **Bienvenida (`bienvenida.tsx`):** La pantalla inicial con botones de "Entrar" y "Registrarse" que precede al login.

### Monitoreo Avanzado (Detalles)
En Flet existen pantallas dedicadas que en Expo han sido simplificadas o no existen:
- **Detalle de Nivel:** Vista ampliada con estadísticas de consumo diario/semanal y capacidad del tinaco.
- **Detalle de Flujo:** Análisis visual del flujo con barras de estado de color dinámico.
- **Detalle de Válvula:** Historial específico de cuándo se abrió/cerró y por quién.
- **Última Fuga:** Pantallazo crítico que se muestra al detectar una fuga, con pasos a seguir y recomendaciones.

### Funciones Inteligentes
- **Sistema Predictivo (`predictivo.tsx`):** Toda la lógica de escaneo inteligente (Modos Ahorro, Balanceado, Preciso) y el cálculo de autonomía (días restantes de agua) no están implementados en Expo.

## 2. Lógica y Funcionalidad

### Gestión de Datos
- **Cálculo de Consumo:** En Flet, la lógica de `consumo_hoy` y `consumo_semana` se calcula comparando lecturas consecutivas durante el polling. En Expo, aunque están en el store, no se actualizan dinámicamente según el flujo.
- **Historial de Acciones:** Falta migrar el registro de acciones generales (quién hizo qué y a qué hora) que Flet guarda en `historial_acciones`.

### Interfaz de Usuario (UI/UX)
- **Notificaciones Real-time:** Flet tiene un banner flotante (`banner_push`) para alertas críticas (fugas). Expo necesita implementar un componente similar o integrar notificaciones nativas.
- **Modos de Simulación:** Los botones para simular datos, fugas y resetear consumos (útiles para demos) no están presentes en la UI de Expo.
- **Lógica de Permisos:** La integración total de [puede('detectar_fugas')](file:///c:/Users/cmatu/nakuy1.4/nakuy1.4/app/store/useGlobalStore.ts#183-193) según el prototipo seleccionado para bloquear/desbloquear funciones en la UI.

## 3. Estado del Store (Zustand)
El store ya cuenta con gran parte de la estructura, pero faltan las siguientes acciones:
- `registrarAccion`: Para guardar eventos en el historial local.
- `login / registro`: Para manejar la persistencia real del usuario (actualmente es muy básico).
- `polling avanzado`: Integrar el cálculo de consumo dentro del ciclo de actualización.

## Próximos Pasos Sugeridos
1. Implementar la pantalla de **Registro** para completar el flujo de Auth.
2. Crear las pantallas de **Detalle** (Nivel, Flujo, Válvula) como rutas hijas o modales.
3. Migrar la lógica del **Sistema Predictivo**, fundamental para el valor agregado de Nakuy.
