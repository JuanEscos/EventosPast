# EventosPast 🏆

Scripts en Python para descargar, procesar y almacenar los resultados de competiciones y pruebas de Agility pasadas.

---

## 📋 Descripción

Este repositorio contiene un conjunto de scripts dedicados a recopilar datos históricos de pruebas de Agility (resultados, tiempos, penalizaciones y clasificaciones). Procesa los datos de competiciones anteriores para archivarlos en formato estructurado (CSV o JSON) o cargarlos en la base de datos de DivertiTrack.

---

## 🛠️ Requisitos e Instalación

### Dependencias de Python
Este proyecto requiere las siguientes librerías:
* `requests` (para consultar endpoints de competiciones históricas)
* `pandas` (para estructurar y guardar datos de resultados)
* `beautifulsoup4` (para parsear datos históricos si se requiere scraping adicional)

### Paso a Paso para la Instalación

1. **Clonar el repositorio**:
   ```bash
   git clone https://github.com/JuanEscos/EventosPast.git
   cd EventosPast
   ```

2. **Crear y activar un entorno virtual**:
   * **En Linux/macOS**:
     ```bash
     python -m venv .venv
     source .venv/bin/activate
     ```
   * **En Windows**:
     ```bash
     python -m venv .venv
     .venv\Scripts\activate
     ```

3. **Crear el archivo `requirements.txt` e instalar dependencias**:
   Crea un archivo llamado `requirements.txt` con el siguiente contenido:
   ```text
   requests
   pandas
   beautifulsoup4
   ```
   Luego instálalas con:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 Ejecución

Para iniciar el procesamiento de eventos pasados:

```bash
python 01EventosPast.py
```
*(Nota: Ajusta el nombre del script según la prueba o año que desees procesar, por ejemplo `02eventsPastINFO.py`).*
