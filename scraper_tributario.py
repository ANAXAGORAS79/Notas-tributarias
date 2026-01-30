#!/usr/bin/env python3
"""
Scraper Tributario Colombia - Fase 1
Monitorea: DIAN, Consejo de Estado, Ministerio de Hacienda
Genera notas en Markdown y feed RSS
"""

import os
import json
import re
from datetime import datetime
from pathlib import Path
import hashlib
import xml.etree.ElementTree as ET
from xml.dom import minidom

# Configuración
BASE_DIR = Path("notas_tributarias")
CACHE_FILE = "cache_documentos.json"
RSS_FILE = "feed_tributario.xml"

# URLs a monitorear
FUENTES = {
    "DIAN": {
        "conceptos": "https://www.dian.gov.co/normatividad/Paginas/Conceptos.aspx",
        "resoluciones": "https://www.dian.gov.co/normatividad/Paginas/Resoluciones.aspx",
        "circulares": "https://www.dian.gov.co/normatividad/Paginas/Circulares.aspx"
    },
    "Consejo_Estado": {
        "sentencias": "https://www.consejodeestado.gov.co/relatoria/"
    },
    "MinHacienda": {
        "decretos": "https://www.minhacienda.gov.co/webcenter/portal/Minhacienda/pages_normatividad/decretos",
        "resoluciones": "https://www.minhacienda.gov.co/webcenter/portal/Minhacienda/pages_normatividad/resoluciones"
    }
}


class ScraperTributario:
    """Scraper para fuentes tributarias colombianas"""
    
    def __init__(self):
        self.cache = self.cargar_cache()
        self.documentos_nuevos = []
        self.crear_estructura_directorios()
    
    def crear_estructura_directorios(self):
        """Crea la estructura de carpetas para las notas"""
        directorios = [
            "DIAN/Conceptos",
            "DIAN/Resoluciones",
            "DIAN/Circulares",
            "Consejo_Estado/Sentencias",
            "MinHacienda/Decretos",
            "MinHacienda/Resoluciones"
        ]
        
        for directorio in directorios:
            (BASE_DIR / directorio).mkdir(parents=True, exist_ok=True)
    
    def cargar_cache(self):
        """Carga el cache de documentos ya procesados"""
        if os.path.exists(CACHE_FILE):
            with open(CACHE_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
    
    def guardar_cache(self):
        """Guarda el cache actualizado"""
        with open(CACHE_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.cache, f, indent=2, ensure_ascii=False)
    
    def generar_id_documento(self, titulo, fecha, entidad):
        """Genera un ID único para cada documento"""
        texto = f"{titulo}_{fecha}_{entidad}"
        return hashlib.md5(texto.encode()).hexdigest()
    
    def limpiar_nombre_archivo(self, texto):
        """Limpia el texto para usarlo como nombre de archivo"""
        # Remover caracteres no permitidos
        texto = re.sub(r'[<>:"/\\|?*]', '', texto)
        # Limitar longitud
        if len(texto) > 100:
            texto = texto[:100]
        return texto.strip()
    
    def crear_nota_markdown(self, documento):
        """
        Crea una nota en formato Markdown
        
        documento = {
            'titulo': str,
            'fecha': str (YYYY-MM-DD),
            'entidad': str,
            'tipo': str,
            'numero': str,
            'tema': str,
            'resumen': str,
            'url': str,
            'normativa_citada': list,
            'tags': list
        }
        """
        
        # Construir contenido Markdown
        contenido = f"""# {documento['titulo']}

**Fecha:** {documento['fecha']}
**Entidad:** {documento['entidad']}
**Tipo:** {documento['tipo']}
"""
        
        if documento.get('numero'):
            contenido += f"**Número/Radicado:** {documento['numero']}\n"
        
        contenido += f"\n## Tema\n{documento.get('tema', 'N/A')}\n"
        
        if documento.get('resumen'):
            contenido += f"\n## Resumen\n{documento['resumen']}\n"
        
        if documento.get('normativa_citada'):
            contenido += "\n## Normativa citada\n"
            for norma in documento['normativa_citada']:
                contenido += f"- {norma}\n"
        
        if documento.get('url'):
            contenido += f"\n## Documento original\n[Ver documento completo]({documento['url']})\n"
        
        if documento.get('tags'):
            contenido += f"\n## Tags\n"
            for tag in documento['tags']:
                contenido += f"#{tag} "
            contenido += "\n"
        
        contenido += f"\n---\n*Generado automáticamente por Scraper Tributario - {datetime.now().strftime('%Y-%m-%d %H:%M')}*\n"
        
        return contenido
    
    def guardar_nota(self, documento, ruta_relativa):
        """Guarda la nota en el archivo correspondiente"""
        # Crear nombre de archivo
        fecha_str = documento['fecha']
        titulo_limpio = self.limpiar_nombre_archivo(documento['titulo'])
        nombre_archivo = f"{fecha_str}_{titulo_limpio}.md"
        
        # Ruta completa
        ruta_completa = BASE_DIR / ruta_relativa / nombre_archivo
        
        # Generar contenido
        contenido = self.crear_nota_markdown(documento)
        
        # Guardar archivo
        with open(ruta_completa, 'w', encoding='utf-8') as f:
            f.write(contenido)
        
        print(f"✅ Nota guardada: {ruta_completa}")
        
        return str(ruta_completa)
    
    def procesar_documento(self, documento, ruta_carpeta):
        """Procesa un documento nuevo"""
        # Generar ID único
        doc_id = self.generar_id_documento(
            documento['titulo'],
            documento['fecha'],
            documento['entidad']
        )
        
        # Verificar si ya fue procesado
        if doc_id in self.cache:
            return False
        
        # Guardar nota
        ruta_archivo = self.guardar_nota(documento, ruta_carpeta)
        
        # Actualizar cache
        self.cache[doc_id] = {
            'titulo': documento['titulo'],
            'fecha': documento['fecha'],
            'ruta': ruta_archivo,
            'procesado': datetime.now().isoformat()
        }
        
        # Agregar a lista de nuevos
        self.documentos_nuevos.append(documento)
        
        return True
    
    def scrape_dian_conceptos(self):
        """Scraper para conceptos DIAN - EJEMPLO"""
        print("\n🔍 Buscando conceptos DIAN...")
        
        # NOTA: Este es un ejemplo con datos ficticios
        # En producción, aquí iría el código real de scraping con requests + BeautifulSoup
        
        # Ejemplo de documento ficticio
        ejemplos = [
            {
                'titulo': 'Concepto 100208192 - IVA en servicios digitales',
                'fecha': datetime.now().strftime('%Y-%m-%d'),
                'entidad': 'DIAN',
                'tipo': 'Concepto',
                'numero': '100208192-001',
                'tema': 'IVA - Servicios digitales - Tarifa aplicable',
                'resumen': 'La DIAN conceptúa sobre la tarifa de IVA aplicable a servicios de streaming prestados por no residentes.',
                'url': 'https://www.dian.gov.co/normatividad/Paginas/Conceptos.aspx',
                'normativa_citada': [
                    'Artículo 420 ET',
                    'Artículo 437-2 ET',
                    'Decreto 1625 de 2016'
                ],
                'tags': ['IVA', 'ServiciosDigitales', 'NoResidentes', 'Streaming']
            }
        ]
        
        for doc in ejemplos:
            self.procesar_documento(doc, "DIAN/Conceptos")
    
    def scrape_dian_resoluciones(self):
        """Scraper para resoluciones DIAN - EJEMPLO"""
        print("\n🔍 Buscando resoluciones DIAN...")
        
        ejemplos = [
            {
                'titulo': 'Resolución 000123 - Actualización tarifas IVA',
                'fecha': datetime.now().strftime('%Y-%m-%d'),
                'entidad': 'DIAN',
                'tipo': 'Resolución',
                'numero': '000123',
                'tema': 'IVA - Actualización de tarifas',
                'resumen': 'Actualización de las tarifas de IVA aplicables a ciertos productos y servicios.',
                'url': 'https://www.dian.gov.co/normatividad/Paginas/Resoluciones.aspx',
                'normativa_citada': [
                    'Ley 2277 de 2022',
                    'Decreto 1625 de 2016'
                ],
                'tags': ['IVA', 'Tarifas', 'Resolución']
            }
        ]
        
        for doc in ejemplos:
            self.procesar_documento(doc, "DIAN/Resoluciones")
    
    def scrape_consejo_estado(self):
        """Scraper para sentencias Consejo de Estado - EJEMPLO"""
        print("\n🔍 Buscando sentencias Consejo de Estado...")
        
        ejemplos = [
            {
                'titulo': 'Sentencia 25000-23-37-000-2023-00001-01 - IVA en exportaciones',
                'fecha': datetime.now().strftime('%Y-%m-%d'),
                'entidad': 'Consejo de Estado',
                'tipo': 'Sentencia',
                'numero': '25000-23-37-000-2023-00001-01',
                'tema': 'IVA - Exportación de servicios - Tarifa 0%',
                'resumen': 'El Consejo de Estado se pronuncia sobre los requisitos para aplicar tarifa 0% en exportación de servicios.',
                'url': 'https://www.consejodeestado.gov.co/',
                'normativa_citada': [
                    'Artículo 481 ET',
                    'Decreto 1165 de 2019'
                ],
                'tags': ['IVA', 'Exportación', 'Servicios', 'Jurisprudencia']
            }
        ]
        
        for doc in ejemplos:
            self.procesar_documento(doc, "Consejo_Estado/Sentencias")
    
    def scrape_minhacienda(self):
        """Scraper para Ministerio de Hacienda - EJEMPLO"""
        print("\n🔍 Buscando decretos MinHacienda...")
        
        ejemplos = [
            {
                'titulo': 'Decreto 001 de 2026 - Reglamentación IVA',
                'fecha': datetime.now().strftime('%Y-%m-%d'),
                'entidad': 'Ministerio de Hacienda',
                'tipo': 'Decreto',
                'numero': '001',
                'tema': 'IVA - Reglamentación',
                'resumen': 'Decreto reglamentario sobre aspectos del IVA en servicios digitales.',
                'url': 'https://www.minhacienda.gov.co/',
                'normativa_citada': [
                    'Ley 2277 de 2022'
                ],
                'tags': ['IVA', 'Decreto', 'Reglamentación']
            }
        ]
        
        for doc in ejemplos:
            self.procesar_documento(doc, "MinHacienda/Decretos")
    
    def generar_rss(self):
        """Genera el feed RSS con todos los documentos nuevos"""
        if not self.documentos_nuevos:
            print("\n📢 No hay documentos nuevos para RSS")
            return
        
        print(f"\n📢 Generando RSS con {len(self.documentos_nuevos)} documentos nuevos...")
        
        # Crear elemento raíz RSS
        rss = ET.Element('rss', version='2.0', attrib={
            'xmlns:atom': 'http://www.w3.org/2005/Atom'
        })
        
        # Canal principal
        channel = ET.SubElement(rss, 'channel')
        
        # Información del canal
        ET.SubElement(channel, 'title').text = 'Actualizaciones Tributarias Colombia'
        ET.SubElement(channel, 'link').text = 'https://github.com/anaxagoras79/notas-tributarias'
        ET.SubElement(channel, 'description').text = 'Actualizaciones automáticas de DIAN, Consejo de Estado y Ministerio de Hacienda'
        ET.SubElement(channel, 'language').text = 'es'
        ET.SubElement(channel, 'lastBuildDate').text = datetime.now().strftime('%a, %d %b %Y %H:%M:%S %z')
        
        # Agregar cada documento como item
        for doc in self.documentos_nuevos:
            item = ET.SubElement(channel, 'item')
            
            ET.SubElement(item, 'title').text = doc['titulo']
            ET.SubElement(item, 'link').text = doc.get('url', '')
            ET.SubElement(item, 'guid', isPermaLink='false').text = self.generar_id_documento(
                doc['titulo'], doc['fecha'], doc['entidad']
            )
            
            descripcion = f"{doc['entidad']} - {doc['tipo']}\n\n{doc.get('resumen', '')}"
            ET.SubElement(item, 'description').text = descripcion
            
            # Fecha de publicación en formato RFC 822
            try:
                fecha_obj = datetime.strptime(doc['fecha'], '%Y-%m-%d')
                fecha_rfc822 = fecha_obj.strftime('%a, %d %b %Y 00:00:00 +0000')
                ET.SubElement(item, 'pubDate').text = fecha_rfc822
            except:
                pass
            
            # Categorías
            ET.SubElement(item, 'category').text = doc['entidad']
            ET.SubElement(item, 'category').text = doc['tipo']
            
            if doc.get('tags'):
                for tag in doc['tags']:
                    ET.SubElement(item, 'category').text = tag
        
        # Convertir a string con formato bonito
        xml_string = minidom.parseString(ET.tostring(rss, encoding='utf-8')).toprettyxml(indent='  ', encoding='utf-8')
        
        # Guardar archivo
        with open(RSS_FILE, 'wb') as f:
            f.write(xml_string)
        
        print(f"✅ RSS generado: {RSS_FILE}")
    
    def ejecutar_scraping(self):
        """Ejecuta todo el proceso de scraping"""
        print("🚀 Iniciando Scraper Tributario - Fase 1")
        print(f"📅 Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*60)
        
        # Ejecutar scrapers
        self.scrape_dian_conceptos()
        self.scrape_dian_resoluciones()
        self.scrape_consejo_estado()
        self.scrape_minhacienda()
        
        # Guardar cache actualizado
        self.guardar_cache()
        
        # Generar RSS
        self.generar_rss()
        
        # Resumen
        print("\n" + "="*60)
        print(f"✅ Scraping completado")
        print(f"📄 Documentos nuevos encontrados: {len(self.documentos_nuevos)}")
        print(f"💾 Cache actualizado con {len(self.cache)} documentos totales")
        
        if self.documentos_nuevos:
            print("\n📋 Documentos nuevos:")
            for doc in self.documentos_nuevos:
                print(f"   • {doc['entidad']}: {doc['titulo']}")


def main():
    """Función principal"""
    scraper = ScraperTributario()
    scraper.ejecutar_scraping()


if __name__ == '__main__':
    main()
