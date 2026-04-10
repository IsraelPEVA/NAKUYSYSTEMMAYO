# 🚀 Guía de Ejecución Completa — NakuySystem

¡Bienvenido! NakuySystem está compuesto por un ecosistema completo para funcionar. Esta guía unificada te explicará todo lo necesario para poner en marcha el Backend, el Microservicio de Inteligencia Artificial y la Aplicación Móvil.

---

## 🏛️ Desglose Arquitectónico

El proyecto utiliza una arquitectura de **microservicios**, dividiendo las responsabilidades para sacar el máximo provecho de cada tecnología:

1. **API Principal (Rust):** Es el corazón de Nakuy y corre en el puerto `8080`. Se encarga de conectarse con la base de datos (MySQL), manejar de forma segura y ultrarrápida a los usuarios, y registrar alertas e interacciones.
2. **Microservicio de IA (Python):** Se ejecuta simultáneamente en el puerto `8081`. Su único propósito es procesar los datos de los sensores y calcular predicciones o detectar anomalías utilizando regresiones y librerías matemáticas.
3. **Aplicación Móvil (React Native + Expo):** El frontend o la cara visible de Nakuy que corre en tu teléfono o emulador. Se comunica con la API Principal.

*Nota: Cuando el backend (Rust) necesita calcular la probabilidad de una fuga o análisis, le solicita al servicio Python (mediante peticiones HTTP locales) el análisis. Por eso deben estar ejecutados ambos a la vez.*

---

## 1. Requisitos Previos

Asegúrate de tener instalados los siguientes componentes en tu sistema:
- **[MySQL Server](https://dev.mysql.com/downloads/installer/)**: Debe estar ejecutándose en `localhost` con el usuario `root` y contraseña `mysql`. Si usas otras credenciales, colócalas en el archivo `backend/.env`.
- **[Python 3](https://www.python.org/downloads/)**
- **[Rust y Cargo](https://rustup.rs/)**
- **[Node.js y npm](https://nodejs.org/)** (Para ejecutar la app de Expo)

---

## 2. 🗄️ Preparación del Entorno y Base de Datos

El backend incluye un script automático que instala la base de datos MySQL y crea las tablas necesarias.

1. Abre una terminal y navega a la carpeta del backend:
   ```bash
   cd nakuy1.4/backend
   ```
2. Instala las dependencias de Python necesarias:
   ```bash
   pip install -r requirements.txt
   ```
   *(Si deseas la funcionalidad avanzada de IA, también puedes instalar `scikit-learn`)*
3. Ejecuta el script de preparación para crear la base de datos y sus tablas:
   ```bash
   python preparar_db.py
   ```
   *Verás mensajes de [OK] indicando que la configuración se realizó. Si ocurre un error, verifica tus credenciales en el archivo `.env` y asegúrate de que MySQL esté activo.*

---

## 3. 🧠 Ejecutar el Microservicio de IA (Python)

El sistema de IA requiere su propia terminal y corre localmente en el puerto `8081`.

1. En la misma terminal o en una nueva (dentro de `nakuy1.4/backend`), ejecuta:
   ```bash
   python ia_service.py
   ```
2. Deberías ver un mensaje indicando que la aplicación Flask se está ejecutando (`Running on http://127.0.0.1:8081`).
   
**IMPORTANTE:** Deja esta terminal abierta, el servicio Rust intentará comunicarse con ella.

---

## 4. ⚙️ Ejecutar la API Principal (Rust)

1. Abre una nueva terminal en `nakuy1.4/backend`.
2. Compila y ejecuta el servidor de Rust:
   ```bash
   cargo run
   ```
   *(Si te encuentras con problemas de "Access Denied" en Windows con los binarios temporales, puedes usar: `cargo run --target-dir %TEMP%\nakuy_target`)*
3. Una vez compilado, ocupará el puerto `8080`.

---

## 5. 📱 Ejecutar la Aplicación y Configuración de Red

Para que la aplicación móvil instalada en tu teléfono o emulador pueda comunicarse con la API de Rust, necesitas que apunten a tu dirección IP local. 

1. **Obtén tu IP Local:**
   - En Windows, abre la terminal y ejecuta `ipconfig`. Busca "Dirección IPv4" (ej. `192.168.1.X`).
2. **Configura la IP en la App:**
   - Abre el archivo `app/constants/index.ts`.
   - Modifica `API_BASE_URL` para coincidir con tu IP y el puerto de Rust (8080):
   ```typescript
   export const API_BASE_URL = 'http://192.168.1.X:8080/api'; // <--- Cambia la X por tu IP real
   ```
   *(Si usas un emulador Android oficial, y los servidores están en tu misma PC, puedes usar `http://10.0.2.2:8080/api`)*
3. **Inicia el servidor de desarrollo:**
   - Abre una terminal nueva en `nakuy1.4/app`.
   - Instala los paquetes:
   ```bash
   npm install
   ```
   - Inicia Expo:
   ```bash
   npx expo start
   ```

¡Opciones listas! Escanea el código QR desde tu app "Expo Go" o utiliza un emulador para entrar a Nakuy.
