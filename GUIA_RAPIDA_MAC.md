# 🚀 Guía Rápida de Inicio - Mac

## ⚡ Setup en 5 minutos

### 1️⃣ Preparar el entorno

Abre **Terminal** (⌘ + Espacio, escribe "Terminal"):

```bash
# Verificar Python
python3 --version
# Debe mostrar Python 3.x

# Verificar pip
pip3 --version
```

### 2️⃣ Crear el proyecto en GitHub

1. Ve a https://github.com
2. Click en **"New repository"**
3. Nombre: `notas-tributarias`
4. Marca como **Public**
5. Marca **"Add a README file"**
6. Click **"Create repository"**

### 3️⃣ Clonar y configurar

```bash
# Ir a tu carpeta de proyectos
cd ~/Documents  # o donde prefieras

# Clonar el repositorio
git clone https://github.com/TU_USUARIO/notas-tributarias.git
cd notas-tributarias

# Copiar los archivos del scraper aquí
# (los que descargaste de Claude)
```

### 4️⃣ Instalar dependencias

```bash
# Crear entorno virtual
python3 -m venv venv

# Activar entorno virtual
source venv/bin/activate

# Instalar librerías
pip3 install requests beautifulsoup4 lxml pyyaml PyPDF2
```

### 5️⃣ Primera ejecución

```bash
# Ejecutar scraper
python3 scraper_tributario.py

# Deberías ver:
# ✅ Nota guardada: notas_tributarias/DIAN/...
# ✅ RSS generado: feed_tributario.xml
```

### 6️⃣ Subir a GitHub

```bash
# Agregar archivos
git add .

# Commit
git commit -m "🚀 Setup inicial del scraper tributario"

# Push
git push origin main
```

---

## 🤖 Automatización diaria

### Opción sencilla: cron

```bash
# Editar crontab
crontab -e

# Agregar (ejecutar todos los días a las 8 AM):
0 8 * * * cd /Users/TU_USUARIO/Documents/notas-tributarias && source venv/bin/activate && python3 scraper_tributario.py && git add . && git commit -m "🤖 Actualización automática" && git push origin main
```

**Importante:** Cambia `/Users/TU_USUARIO/Documents/notas-tributarias` por la ruta real de tu carpeta.

Para encontrar tu ruta exacta:
```bash
cd notas-tributarias
pwd
# Copia el resultado
```

---

## 📱 Activar GitHub Pages (para RSS)

1. Ve a tu repositorio en GitHub
2. **Settings** → **Pages**
3. En "Source": **Deploy from branch**
4. Branch: **main** / Folder: **/ (root)**
5. Click **Save**
6. Espera 2 minutos

Tu RSS estará en:
```
https://TU_USUARIO.github.io/notas-tributarias/feed_tributario.xml
```

Agrega esa URL a Feedly/Inoreader.

---

## 🎯 Comandos útiles

```bash
# Ver última ejecución
python3 scraper_tributario.py

# Ver estructura de notas
ls -R notas_tributarias/

# Ver una nota específica
cat "notas_tributarias/DIAN/Conceptos/2026-01-30_Concepto 100208192 - IVA en servicios digitales.md"

# Actualizar manualmente GitHub
git add .
git commit -m "Actualización manual"
git push origin main

# Ver estado de Git
git status

# Ver logs de cron (si configuraste automatización)
grep CRON /var/log/system.log
```

---

## 📝 Apps recomendadas para Mac

Para ver/editar las notas Markdown:

1. **Obsidian** (gratis) - Crea red de conocimiento
   - Descarga: https://obsidian.md
   - Abre la carpeta `notas_tributarias` como "Vault"

2. **iA Writer** (pago) - Minimalista y hermosa
   
3. **VS Code** (gratis) - Si ya programas
   - Instala extensión "Markdown All in One"

4. **MacDown** (gratis) - Simple y efectivo
   - Descarga: https://macdown.uranusjr.com

---

## ⚠️ Troubleshooting rápido

**No funciona cron:**
```bash
# Verificar si cron tiene permisos
# System Preferences → Security & Privacy → Full Disk Access
# Agregar: /usr/sbin/cron
```

**Error de permisos:**
```bash
chmod +x run_scraper.sh
```

**Git pide contraseña siempre:**
```bash
# Guardar credenciales
git config --global credential.helper osxkeychain
```

---

## 🎓 Próximos pasos

Una vez que esté funcionando:

1. ✅ Revisa las notas generadas en `notas_tributarias/`
2. ✅ Suscríbete al RSS en Feedly
3. ✅ Personaliza `config.yaml` si quieres
4. ✅ Espera a mañana para ver la automatización funcionando

---

## 🆘 Necesitas ayuda?

Si algo no funciona:

1. Verifica la salida del script: `python3 scraper_tributario.py`
2. Revisa que las rutas sean correctas
3. Confirma que Python esté instalado
4. Verifica conexión a internet

---

**¡Listo! Tu sistema de notas tributarias automáticas está funcionando** 🎉

Cada día a las 8 AM:
- ✅ Buscará actualizaciones
- ✅ Generará notas nuevas
- ✅ Actualizará el RSS
- ✅ Subirá cambios a GitHub
- ✅ Te notificará vía RSS
