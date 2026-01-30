#!/bin/bash
# Script de automatización para Mac
# Ejecuta el scraper tributario diariamente

# Configuración
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
LOG_DIR="$SCRIPT_DIR/logs"
LOG_FILE="$LOG_DIR/scraper_$(date +%Y%m%d).log"

# Crear directorio de logs si no existe
mkdir -p "$LOG_DIR"

# Función de log
log() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

log "========================================="
log "Iniciando Scraper Tributario Automático"
log "========================================="

# Cambiar al directorio del script
cd "$SCRIPT_DIR" || exit 1

# Activar entorno virtual si existe
if [ -d "venv" ]; then
    log "Activando entorno virtual..."
    source venv/bin/activate
fi

# Ejecutar scraper
log "Ejecutando scraper..."
python3 scraper_tributario.py >> "$LOG_FILE" 2>&1

SCRAPER_EXIT_CODE=$?

if [ $SCRAPER_EXIT_CODE -eq 0 ]; then
    log "✅ Scraper ejecutado exitosamente"
    
    # Commit y push a GitHub
    log "Subiendo cambios a GitHub..."
    
    git add .
    git commit -m "🤖 Actualización automática - $(date '+%Y-%m-%d %H:%M')" >> "$LOG_FILE" 2>&1
    git push origin main >> "$LOG_FILE" 2>&1
    
    GIT_EXIT_CODE=$?
    
    if [ $GIT_EXIT_CODE -eq 0 ]; then
        log "✅ Cambios subidos a GitHub exitosamente"
    else
        log "⚠️ Error al subir cambios a GitHub (Exit code: $GIT_EXIT_CODE)"
    fi
else
    log "❌ Error en scraper (Exit code: $SCRAPER_EXIT_CODE)"
fi

log "Proceso completado"
log "========================================="

# Limpiar logs antiguos (mantener últimos 30 días)
find "$LOG_DIR" -name "scraper_*.log" -mtime +30 -delete

exit $SCRAPER_EXIT_CODE
