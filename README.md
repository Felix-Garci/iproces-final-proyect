# Text-to-SQL Agents 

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

