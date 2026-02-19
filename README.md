1. crear carpeta data/ y meter dentro database.db
2. pasar de .env.example a .env y rellenar las claves y la direccion data/nombrebasedatos.db
3. python -m venv .venv
4. source . .venv/bin actibate
5. pip install -r requirements.txt
6. python run_ingestion.py 
7. python main.py

# Título de tu Proyecto

*Añade aquí una breve descripción de tu proyecto (por ejemplo: "Sistema multi-agente para Text-to-SQL construido desde cero").*

## Configuración Inicial

1. **Prepara la base de datos:** Crea una carpeta llamada `data/` en el directorio raíz del proyecto y coloca dentro tu archivo de base de datos (`database.db`).

2. **Configura el entorno:** Copia el archivo de ejemplo `.env.example` y renómbralo a `.env`. Luego, ábrelo y rellena:
   * Tus credenciales o claves de API .
   * La ruta hacia tu base de datos (por ejemplo: `data/database.db`).

## Instalación

3. **Crea el entorno virtual:**
   ```bash
   python -m venv .venv
   ```
4. **Activa el entorno virtual:**

   ```bash
   source .venv/bin/activate
   ```

5. **Instala las dependencias:**

    ```bash
    pip install -r requirements.txt
    ```
## Ejecución

**Ingesta de datos:** 
Ejecuta el script de ingesta (solo necesitas hacerlo la primera vez o cuando la base de datos cambie).

```bash
python run_ingestion.py
```

Inicia la aplicación: Ejecuta el orquestador principal de agentes.

```bash
python main.py
```

