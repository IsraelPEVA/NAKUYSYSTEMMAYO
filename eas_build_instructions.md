# Guía: Cómo generar un archivo APK usando Expo Application Services (EAS)

Esta guía documenta los pasos necesarios para convertir el proyecto de React Native (previamente migrado a Expo) en un archivo instalable `.apk` para Android utilizando la nube de Expo.

## Requisitos Previos
Tener una cuenta gratuita en [Expo.dev](https://expo.dev).

---

## Pasos de Instalación y Compilación

### 1. Instalar la herramienta EAS CLI
El CLI de EAS es necesario para comunicarnos con los servidores de Expo y enviarle nuestro código.
Abre tu consola o terminal (asegúrate de que tienes Node.js instalado) y ejecuta el siguiente comando:

```bash
npm install -g eas-cli
```

### 2. Iniciar Sesión en Expo
Navega a la carpeta de tu aplicación (`nakuy1.4/app`) e inicia sesión con el CLI:

```bash
eas login
```
*Se te pedirán tus credenciales de expo.dev. Ingresa tu usuario y contraseña.*

### 3. Configurar el Proyecto (EAS Configure)
A continuación, vincula la aplicación local a tu cuenta en los servidores ejecutando:

```bash
eas build:configure
```
- La consola te preguntará para qué plataformas quieres configurar tu aplicación; selecciona **Android** (o *All*).  
- Esto generará un archivo `eas.json` en la raíz de tu proyecto.

### 4. Configurar el archivo `eas.json` para sacar un `.apk`
Por defecto, al ejecutar un comando de build para la nube, EAS generará un archivo `.aab` (Android App Bundle) optimizado para la Google Play Store. Dado que quieres un `.apk` directo, debes indicárselo.

Abre el archivo `eas.json` que se acaba de crear y modifica el perfil llamado `preview` (o crea uno nuevo) para que incluya `"buildType": "apk"`. Debería verse algo parecido a esto:

```json
{
  "cli": {
    "version": ">= 8.0.0"
  },
  "build": {
    "development": {
      "developmentClient": true,
      "distribution": "internal"
    },
    "preview": {
      "distribution": "internal",
      "android": {
        "buildType": "apk"
      }
    },
    "production": {}
  },
  "submit": {
    "production": {}
  }
}
```

### 5. Lanzar la Compilación (Build)
Con la configuración lista, ya puedes enviarle la orden de construcción a la nube. En la raíz de tu carpeta `app`, ejecuta:

```bash
eas build -p android --profile preview
```

**Durante el proceso:**
- EAS verificará tu proyecto, lo subirá y lo pondrá en la cola de compilación.
- Si te pregunta algo acerca del "Keystore" (llaves de firma digital), puedes responder afirmativamente (presionando `Y` para *Yes*) para que Expo genere una llave automáticamente por ti.
- La consola mostrará un enlace o un estado de avance.
- Puedes cerrar la terminal si lo deseas, o hacer clic en el enlace para abrir un panel de Expo en tu navegador viendo el progreso en vivo.

### 6. Descarga y prueba
Cuando el proceso de *build* haya finalizado (usualmente en un tiempo menor a 5 o 10 minutos), el enlace de la terminal te llevará a una página de descarga donde puedes bajar tu archivo **`.apk`**. Pásalo a tu dispositivo Android usando un cable, correo o cualquier servicio en la nube y ábrelo para instalar.
