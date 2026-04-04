# 📋 NakuySystem — Comandos Completos
## Orange Pi + APK Android + QR para compartir

---

## ✅ ESTADO ACTUAL DE LA IA EN EL PROYECTO

La IA **YA ESTÁ INTEGRADA** en el proyecto. Estos son los archivos que la conforman:

```
nakuy1.4/
├── backend/
│   ├── ia_service.py              ← Microservicio IA (Python/Flask, puerto 8081)
│   ├── preparar_db.py             ← Crea la DB antes de compilar (1 sola vez)
│   ├── migrations/
│   │   └── 0004_predicciones.sql  ← Tabla donde se guardan las predicciones
│   └── src/routes/
│       └── prediccion.rs          ← Rust expone GET /api/prediccion
└── frontend/
    ├── api/api_client.py          ← get_prediccion() llama al backend
    └── screens/predictivo.py      ← Pantalla "Monitoreo Predictivo" (NakuySmart)
```

**Flujo completo:**
```
App Flet → GET /api/prediccion → Rust → GET /prediccion (Python IA) → SQLite → respuesta
```

---

## 🖥️ PARTE 1 — LAPTOP (demo INNOVATEC, ya funciona hoy)

### Instalar dependencias (1 sola vez)
```powershell
# Python — librerías del microservicio IA
pip install flask==3.0.3 scikit-learn==1.4.2 numpy==1.26.4 requests==2.31.0

# Verificar
python -c "import flask, sklearn, numpy, requests; print('✅ Todo OK')"
```

### Primera vez — preparar la base de datos
```powershell
cd D:\TecNM\INOVATEC\nakuy1.4\backend
python preparar_db.py
# Resultado: "✅ nakuy.db creada con todas las tablas"
```

### Compilar Rust (primera vez tarda ~5 min)
```powershell
cd D:\TecNM\INOVATEC\nakuy1.4\backend
cargo build --release
# Resultado final: "Finished release [optimized] target(s)"
```

### Iniciar todo (3 terminales cada vez que quieras usar)
```powershell
# ── TERMINAL 1 — Backend Rust ─────────────────────────────────────────────────
cd D:\TecNM\INOVATEC\nakuy1.4\backend
cargo run
# Esperar: "🚀 NakuySystem backend en http://0.0.0.0:8080"

# ── TERMINAL 2 — Microservicio IA ────────────────────────────────────────────
cd D:\TecNM\INOVATEC\nakuy1.4\backend
python ia_service.py
# Esperar: "🧠 NakuySystem IA Service → http://127.0.0.1:8081"
# El aviso "development server" es NORMAL, no es un error.

# ── TERMINAL 3 — App Flet ────────────────────────────────────────────────────
cd D:\TecNM\INOVATEC\nakuy1.4\frontend
py -3.11 main.py
```

### Verificar que todo conecta (opcional)
```powershell
# En una terminal nueva:
curl http://127.0.0.1:8080/api/nivel          # debe devolver JSON con nivel
curl http://127.0.0.1:8081/salud              # debe devolver {"estado":"activo"}
curl http://127.0.0.1:8080/api/prediccion     # debe devolver predicción IA
```

---

## 🍊 PARTE 2 — ORANGE PI (cuando lo tengas)

### Requisitos previos en el Orange Pi
```bash
# Conectarse por SSH desde tu laptop (reemplaza la IP)
ssh usuario@192.168.1.XX

# Verificar que Python 3 está instalado
python3 --version   # debe ser 3.10 o superior

# Instalar Rust si no está
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
source ~/.cargo/env
rustc --version   # debe mostrar versión
```

### Copiar el proyecto al Orange Pi
```powershell
# Desde PowerShell en tu laptop (reemplaza 192.168.1.XX con IP real del Orange Pi)
scp -r D:\TecNM\INOVATEC\nakuy1.4 usuario@192.168.1.XX:/opt/nakuy
```

### Instalar dependencias en el Orange Pi
```bash
# Conectado por SSH al Orange Pi:

# Dependencias del sistema
sudo apt update
sudo apt install -y python3-pip sqlite3 nginx

# Librerías Python para la IA
pip3 install flask scikit-learn numpy

# Verificar
python3 -c "import flask, sklearn, numpy; print('✅ OK')"
```

### Preparar la DB y compilar (1 sola vez)
```bash
cd /opt/nakuy/backend

# Crear la base de datos
python3 preparar_db.py

# Compilar el backend Rust (en Orange Pi tarda ~15-20 min la primera vez)
cargo build --release

# Verificar que compiló
ls -la target/release/nakuy-backend
```

### Instalar servicios systemd (arrancan solos al encender el Orange Pi)
```bash
# Servicio 1 — Backend Rust
sudo cp /opt/nakuy/deployment/nakuy-backend.service /etc/systemd/system/

# Servicio 2 — Microservicio IA
sudo cp /opt/nakuy/deployment/nakuy-ia.service /etc/systemd/system/

# Activar y arrancar ambos
sudo systemctl daemon-reload
sudo systemctl enable nakuy-backend nakuy-ia
sudo systemctl start  nakuy-backend nakuy-ia

# Verificar que están corriendo
sudo systemctl status nakuy-backend
sudo systemctl status nakuy-ia

# Ver logs en tiempo real
sudo journalctl -u nakuy-backend -f
sudo journalctl -u nakuy-ia -f
```

### Configurar la IP en la app (IMPORTANTE)
```python
# Editar: frontend/api/api_client.py
# Cambiar esta línea con la IP real del Orange Pi:
BASE_URL = "http://192.168.1.XX:8080/api"
#                   ^^^^^^^^^^^^^ IP del Orange Pi en tu red WiFi
```

### Verificar que todo funciona desde el Orange Pi
```bash
# Desde el propio Orange Pi
curl http://127.0.0.1:8080/api/nivel
curl http://127.0.0.1:8081/salud
curl http://127.0.0.1:8080/api/prediccion

# Desde tu laptop (verifica conectividad WiFi)
curl http://192.168.1.XX:8080/api/nivel
```

---

## 📱 PARTE 3 — GENERAR APK ANDROID

### Paso 1 — Instalar dependencias para el build APK (1 sola vez)
```powershell
# Instalar flet con soporte de build
pip install flet[build]

# Instalar Android SDK y Java (flet lo hace automáticamente)
# Si pide instalar Android Studio, instálalo desde: https://developer.android.com/studio
# Versión Java requerida: Java 17 (no 21, no 25)

# Verificar Java 17
java -version   # debe decir "17.x.x"

# Si tienes Java 25 instalado, instalar Java 17:
# Descargar desde: https://adoptium.net/es/temurin/releases/?version=17
# Luego en PowerShell:
# $env:JAVA_HOME = "C:\Program Files\Eclipse Adoptium\jdk-17.x.x.x-hotspot"
```

### Paso 2 — Cambiar la IP al Orange Pi antes de compilar
```python
# En frontend/api/api_client.py cambiar:
BASE_URL = "http://192.168.1.XX:8080/api"
# Donde XX es la IP fija del Orange Pi en tu red
```

### Paso 3 — Compilar el APK
```powershell
cd D:\TecNM\INOVATEC\nakuy1.4\frontend

# Comando completo de build (tarda 5-10 min la primera vez)
flet build apk `
  --project NakuySystem `
  --product "NakuySystem" `
  --org com.tecnm.nakuy `
  --description "Sistema inteligente de monitoreo de agua" `
  --build-number 1 `
  --build-version 1.0.0

# El APK queda en:
# D:\TecNM\INOVATEC\nakuy1.4\frontend\build\apk\app-release.apk
```

### Paso 4 — Instalar el APK en Android (para probar)
```powershell
# Opción A — Copiar el APK al teléfono por USB y abrir desde Archivos
# En el teléfono: Configuración → Seguridad → "Fuentes desconocidas" → Activar

# Opción B — Instalar con ADB (si tienes Android Studio instalado)
# Conectar teléfono por USB con depuración USB activada
adb install build\apk\app-release.apk
```

---

## 📷 PARTE 4 — GENERAR QR PARA COMPARTIR EL APK

### Método A — QR que descarga el APK directamente (recomendado para INNOVATEC)

#### Paso 1 — Subir el APK a Google Drive y obtener enlace público
```
1. Sube build/apk/app-release.apk a Google Drive
2. Clic derecho → "Compartir" → "Cualquier persona con el enlace"
3. Clic en "Copiar enlace"
   El enlace será algo como:
   https://drive.google.com/file/d/XXXXXXXXXXXXX/view?usp=sharing

4. Convertir a enlace de descarga directa:
   Cambiar: /file/d/XXXXXXXXXXXXX/view?usp=sharing
   Por:     /uc?export=download&id=XXXXXXXXXXXXX
```

#### Paso 2 — Generar el QR desde Python
```powershell
# Instalar generador de QR
pip install qrcode[pil]

# Generar el QR (reemplaza el ID con el tuyo de Google Drive)
python -c "
import qrcode
url = 'https://drive.google.com/uc?export=download&id=TU_ID_AQUI'
qr = qrcode.make(url)
qr.save('NakuySystem_QR.png')
print('✅ QR guardado como NakuySystem_QR.png')
"
```

#### Paso 3 — QR con logo (versión profesional para presentación)
```powershell
python -c "
import qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers import RoundedModuleDrawer
from PIL import Image

url = 'https://drive.google.com/uc?export=download&id=TU_ID_AQUI'

qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H)
qr.add_data(url)
qr.make(fit=True)

img = qr.make_image(
    image_factory=StyledPilImage,
    module_drawer=RoundedModuleDrawer()
)
# Guardar QR profesional
img.save('NakuySystem_QR_pro.png')
print('✅ QR profesional guardado')
"
```

### Método B — QR con servidor local (para demo presencial sin internet)

Si el jurado está en la misma red WiFi que tu laptop:

```powershell
# Instalar servidor HTTP simple
pip install flask

# Servir el APK desde tu laptop
python -c "
from flask import Flask, send_file
import qrcode, socket

app = Flask(__name__)

@app.route('/')
def descargar():
    return send_file('build/apk/app-release.apk',
                     as_attachment=True,
                     download_name='NakuySystem.apk')

# Obtener IP de la laptop
ip = socket.gethostbyname(socket.gethostname())
url = f'http://{ip}:9000'
print(f'🔗 URL de descarga: {url}')

# Generar QR
qr = qrcode.make(url)
qr.save('QR_descarga_local.png')
print('📷 QR guardado: QR_descarga_local.png')
print('Escanea el QR para descargar la app')
print('Ctrl+C para detener')

app.run(host='0.0.0.0', port=9000)
" 
# El QR estará en QR_descarga_local.png
# Los jueces escanean y el APK se descarga directo a su Android
```

---

## 📊 RESUMEN — ¿Qué hace falta para el día de INNOVATEC?

| Tarea | Estado | Qué hacer |
|-------|--------|-----------|
| Backend Rust compilado | ✅ Listo | `cargo run` |
| Microservicio IA | ✅ Listo | `python ia_service.py` |
| App Flet desktop | ✅ Listo | `py -3.11 main.py` |
| APK Android | ⏳ Pendiente | `flet build apk` |
| QR para jueces | ⏳ Pendiente | Método A o B arriba |
| Orange Pi configurado | ⏳ Cuando llegue | Parte 2 de esta guía |

---

## 🚨 ERRORES FRECUENTES Y SOLUCIONES RÁPIDAS

```
Error: "JAVA_HOME is not set"
Fix:  $env:JAVA_HOME = "C:\Program Files\Java\jdk-17"

Error: "SDK location not found"
Fix:  Instalar Android Studio, aceptar licencias:
      cd %ANDROID_HOME%\cmdline-tools\latest\bin
      sdkmanager --licenses

Error: "ia_no_disponible" en la app
Fix:  Abrir Terminal 2 y ejecutar: python ia_service.py

Error: "Connection refused" en app con Orange Pi
Fix:  Verificar IP en api_client.py y que el Orange Pi está encendido
      ping 192.168.1.XX   (debe responder)
```
