# Guía de Ejecución — NakuySystem

Esta guía explica los pasos necesarios para poner en marcha el ecosistema completo de Nakuy (Backend, IA y App Móvil).

## 1. Preparación de la Base de Datos
Antes de ejecutar el sistema por primera vez, debes crear la base de datos local:

1. Abre una terminal y navega a la carpeta `backend/`.
2. Ejecuta el script de preparación:
   ```bash
   python preparar_db.py
   ```
   *Esto creará el archivo `nakuy.db` con todas las tablas necesarias.*

## 2. Ejecutar el Backend (Rust)
El backend procesa los datos de los sensores y la lógica principal.

1. En la carpeta `backend/`, ejecuta:
   ```bash
   cargo run
   ```
   *Si encuentras errores de "access denied" (proceso no puede acceder al archivo) en Windows, utiliza:*
   ```bash
   cargo run --target-dir %TEMP%\nakuy_target
   ```

## 3. Ejecutar el Servicio de IA (Python)
Este servicio calcula las predicciones de consumo y detecta anomalías.

1. Asegúrate de tener las dependencias instaladas (solo la primera vez):
   ```bash
   pip install flask requests numpy scikit-learn
   ```
2. En la carpeta `backend/`, ejecuta:

   ```bash
   python ia_service.py
   ```
   *El servicio correrá en `http://127.0.0.1:8081`.*

## 4. Ejecutar la Aplicación (Expo)
La interfaz de usuario móvil.

1. Abre una nueva terminal y navega a la carpeta `app/`.
2. Instala las dependencias (si no lo has hecho):
   ```bash
   npm install
   ```
3. Inicia el servidor de Expo:
   ```bash
   npx expo start
   ```

## 5. Configuración de Red (Importante)
Para que la aplicación móvil pueda comunicarse con el backend:

1. Busca tu dirección IP local. En Windows ejecuta `ipconfig` en la terminal (busca "Dirección IPv4" en la sección Wi-Fi).
2. Asegúrate de que coincida con la definida en: `app/constants/index.ts`.
   ```typescript
   export const API_BASE_URL = 'http://192.168.1.66:8080/api'; // Cambia el .66 por tu IP real
   ```
3. Si usas el **emulador de Android**, puedes usar `http://10.0.2.2:8080/api` para conectar con el host.

---
**Nota:** El Backend y el Servicio de IA deben estar ejecutándose para que la App muestre datos y estadísticas.
