# 🏛️ Scraper Tributario Colombia - Fase 1

Sistema automático de monitoreo y documentación de actualizaciones tributarias en Colombia.

## 📋 Fuentes Monitoreadas

### ✅ Implementado en Fase 1:
- **DIAN** - Conceptos, resoluciones y circulares
- **Consejo de Estado** - Sentencias tributarias
- **Ministerio de Hacienda** - Decretos y resoluciones

### 🔜 Próximas Fases:
- Fase 2: Corte Constitucional, CTCP, Congreso
- Fase 3: Supersociedades, fuentes especializadas

---

## 🚀 Instalación en Mac

### Paso 1: Clonar o crear el repositorio

```bash
# Si ya tienes un repositorio en GitHub
git clone https://github.com/anaxagoras79/notas-tributarias.git
cd notas-tributarias

# O crear uno nuevo
mkdir notas-tributarias
cd notas-tributarias
git init
```

### Paso 2: Copiar los archivos

Copia estos archivos al directorio:
- `scraper_tributario.py`
- `config.yaml`
- `run_scraper.sh`
- `README.md` (este archivo)

### Paso 3: Instalar dependencias de Python

```bash
# Crear entorno virtual (recomendado)
python3 -m venv venv
source venv/bin/activate

# Instalar librerías necesarias
pip3 install requests beautifulsoup4 lxml pyyaml

# O usar requirements.txt (si lo tienes)
pip3 install -r requirements.txt
```

### Paso 4: Dar permisos de ejecución al script

```bash
chmod +x run_scraper.sh
```

---

## 🎯 Uso

### Ejecución Manual

```bash
# Ejecutar el scraper una vez
python3 scraper_tributario.py

# O usando el script de automatización
./run_scraper.sh
```

### Primera Ejecución

La primera vez que ejecutes el scraper:
1. Creará la estructura de carpetas
2. Generará notas de ejemplo
3. Creará el archivo `cache_documentos.json`
4. Generará el feed RSS

**Resultado:**
```
notas_tributarias/
├── DIAN/
│   ├── Conceptos/
│   │   └── 2026-01-29_Concepto_100208192_IVA_servicios_digitales.md
│   ├── Resoluciones/
│   │   └── 2026-01-29_Resolucion_000123_Actualizacion_tarifas.md
│   └── Circulares/
├── Consejo_Estado/
│   └── Sentencias/
│       └── 2026-01-29_Sentencia_25000_IVA_exportaciones.md
├── MinHacienda/
│   ├── Decretos/
│   │   └── 2026-01-29_Decreto_001_Reglamentacion_IVA.md
│   └── Resoluciones/
└── feed_tributario.xml
```

---

## ⚙️ Automatización Diaria

### Opción 1: Usar cron (Tradicional)

```bash
# Editar crontab
crontab -e

# Agregar esta línea (ejecutar todos los días a las 8:00 AM)
0 8 * * * /ruta/completa/a/tu/carpeta/run_scraper.sh

# Ejemplo real:
0 8 * * * /Users/tuusuario/notas-tributarias/run_scraper.sh
```

**Otros horarios útiles:**
```bash
# Cada día a las 6:00 AM
0 6 * * * /ruta/al/script/run_scraper.sh

# Cada día a las 2:00 PM
0 14 * * * /ruta/al/script/run_scraper.sh

# Dos veces al día (9 AM y 5 PM)
0 9,17 * * * /ruta/al/script/run_scraper.sh

# Cada hora de 8 AM a 6 PM (días laborables)
0 8-18 * * 1-5 /ruta/al/script/run_scraper.sh
```

### Opción 2: Usar launchd (Nativo de Mac - Más robusto)

Crear archivo de configuración:

```bash
# Crear el archivo plist
nano ~/Library/LaunchAgents/com.scrapertributario.daily.plist
```

Contenido del archivo:
```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.scrapertributario.daily</string>
    
    <key>ProgramArguments</key>
    <array>
        <string>/ruta/completa/a/run_scraper.sh</string>
    </array>
    
    <key>StartCalendarInterval</key>
    <dict>
        <key>Hour</key>
        <integer>8</integer>
        <key>Minute</key>
        <integer>0</integer>
    </dict>
    
    <key>StandardOutPath</key>
    <string>/tmp/scraper-stdout.log</string>
    
    <key>StandardErrorPath</key>
    <string>/tmp/scraper-stderr.log</string>
</dict>
</plist>
```

Cargar la tarea:
```bash
launchctl load ~/Library/LaunchAgents/com.scrapertributario.daily.plist

# Ver si está cargada
launchctl list | grep scrapertributario

# Para desactivar (si lo necesitas)
launchctl unload ~/Library/LaunchAgents/com.scrapertributario.daily.plist
```

---

## 🔄 Sincronización con GitHub

### Configuración Inicial

```bash
# 1. Crear repositorio en GitHub (si no existe)
# Ve a github.com y crea un nuevo repositorio llamado "notas-tributarias"

# 2. Configurar Git localmente
git config user.name "Tu Nombre"
git config user.email "tu@email.com"

# 3. Conectar con GitHub
git remote add origin https://github.com/anaxagoras79/notas-tributarias.git

# 4. Hacer el primer commit
git add .
git commit -m "🚀 Configuración inicial del scraper tributario"
git branch -M main
git push -u origin main
```

### Autenticación con GitHub

**Opción A: Personal Access Token (Recomendado)**

1. Ve a GitHub → Settings → Developer settings → Personal access tokens
2. Generate new token (classic)
3. Selecciona permisos: `repo`
4. Copia el token

```bash
# Usar el token como contraseña cuando hagas push
# O configurar credential helper:
git config --global credential.helper osxkeychain
```

**Opción B: SSH (Más seguro)**

```bash
# Generar clave SSH
ssh-keygen -t ed25519 -C "tu@email.com"

# Agregar clave a GitHub
cat ~/.ssh/id_ed25519.pub
# Copia el contenido y pégalo en GitHub → Settings → SSH Keys

# Cambiar remote a SSH
git remote set-url origin git@github.com:anaxagoras79/notas-tributarias.git
```

---

## 📱 Suscribirse al Feed RSS

Una vez configurado y ejecutándose, tu feed RSS estará en:

```
https://anaxagoras79.github.io/notas-tributarias/feed_tributario.xml
```

**Para habilitarlo:**

1. Ve a tu repositorio en GitHub
2. Settings → Pages
3. Source: Deploy from branch `main` / `(root)`
4. Save
5. Espera 2-3 minutos

Luego agrega esa URL a tu lector RSS (Feedly, Inoreader, etc.)

---

## 📁 Estructura de las Notas

Cada nota generada tiene este formato:

```markdown
# [Título del documento]

**Fecha:** YYYY-MM-DD
**Entidad:** [DIAN/Consejo de Estado/MinHacienda]
**Tipo:** [Concepto/Resolución/Sentencia/Decreto]
**Número/Radicado:** [si aplica]

## Tema
[Tema principal del documento]

## Resumen
[Resumen del contenido]

## Normativa citada
- Artículo X
- Ley Y
- Decreto Z

## Documento original
[Enlace al PDF o página oficial]

## Tags
#Tag1 #Tag2 #Tag3

---
*Generado automáticamente por Scraper Tributario*
```

---

## 🛠️ Personalización

### Modificar configuración

Edita el archivo `config.yaml`:

```yaml
# Cambiar URLs de fuentes
fuentes:
  dian:
    conceptos: "tu_url_aqui"

# Agregar filtros
filtros:
  palabras_clave:
    - "IVA"
    - "Renta"
    # Agrega más...
```

### Agregar nuevas fuentes

Edita `scraper_tributario.py` y agrega nuevos métodos:

```python
def scrape_nueva_fuente(self):
    """Scraper para nueva fuente"""
    # Tu código aquí
    pass
```

---

## 📊 Logs y Monitoreo

Los logs se guardan en:
```
logs/scraper_YYYYMMDD.log
```

Ver el último log:
```bash
tail -f logs/scraper_$(date +%Y%m%d).log
```

Ver todos los errores:
```bash
grep "❌\|ERROR" logs/scraper_*.log
```

---

## 🔍 Troubleshooting

### Error: "ModuleNotFoundError"

```bash
# Instalar dependencias faltantes
pip3 install requests beautifulsoup4 lxml pyyaml
```

### Error: "Permission denied" al ejecutar run_scraper.sh

```bash
chmod +x run_scraper.sh
```

### No se generan documentos nuevos

1. Verifica que las URLs en `config.yaml` sean correctas
2. Revisa el log: `logs/scraper_YYYYMMDD.log`
3. Elimina `cache_documentos.json` y vuelve a ejecutar

### Git push falla

```bash
# Verificar configuración
git config --list

# Verificar remote
git remote -v

# Probar push manual
git push origin main
```

---

## 🎓 Próximos Pasos

### Fase 2 (Complementarios):
- [ ] Corte Constitucional
- [ ] CTCP
- [ ] Congreso (proyectos de ley)

### Fase 3 (Especializados):
- [ ] Supersociedades
- [ ] Superintendencia Financiera
- [ ] Fuentes sectoriales

### Mejoras futuras:
- [ ] IA para generar resúmenes automáticos
- [ ] Análisis de cambios normativos
- [ ] Alertas por email/Slack
- [ ] Dashboard web
- [ ] Búsqueda avanzada

---

## 📞 Soporte

Si tienes problemas o dudas:
1. Revisa este README
2. Consulta los logs
3. Busca en GitHub Issues

---

## 📄 Licencia

Uso personal y educativo.

---

**¡Feliz scraping tributario!** 🚀🏛️📊
