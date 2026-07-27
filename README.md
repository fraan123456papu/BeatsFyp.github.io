# BeatsFyp

Plataforma web profesional para la subida y gestión de archivos de audio en formatos MP3 y WAV. Diseñada para productores musicales y artistas.

## Características

- Subida de archivos MP3 y WAV
- Gestión de biblioteca musical
- Reproductor de audio integrado
- Descarga de canciones
- Interfaz dark mode minimalista
- API REST con Flask
- Base de datos SQLite

## Estructura del Proyecto

```
beatsfyp/
│
├── backend/
│   ├── app.py              # Aplicación Flask principal
│   ├── database.py         # Módulo de base de datos SQLite
│   ├── config.py           # Configuración del backend
│   ├── requirements.txt    # Dependencias de Python
│   ├── uploads/            # Carpeta de archivos subidos
│   └── beatsfyp.db         # Base de datos (se crea automáticamente)
│
├── frontend/
│   ├── index.html          # Página principal
│   ├── upload.html         # Página de subida
│   ├── library.html        # Página de biblioteca
│   ├── css/
│   │   └── style.css       # Estilos dark mode
│   └── js/
│       ├── config.js       # Configuración de API URL
│       └── app.js          # Lógica JavaScript
│
├── .github/
│   └── workflows/
│       └── deploy-github-pages.yml  # Workflow para GitHub Pages
│
├── .gitignore
└── README.md
```

## Instalación y Ejecución Local

### Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Configuración del Backend

1. Navega a la carpeta del backend:
```bash
cd backend
```

2. Crea un entorno virtual:
```bash
python -m venv venv
```

3. Activa el entorno virtual:

**En Windows:**
```bash
venv\Scripts\activate
```

**En Linux/Mac:**
```bash
source venv/bin/activate
```

4. Instala las dependencias:
```bash
pip install -r requirements.txt
```

5. Ejecuta la aplicación:
```bash
python app.py
```

El servidor se iniciará en: `http://localhost:5000`

### Configuración del Frontend

El frontend está diseñado para funcionar con el backend local. Por defecto, la URL de la API está configurada en `frontend/js/config.js`:

```javascript
const CONFIG = {
    API_URL: "http://localhost:5000"
};
```

Para abrir el frontend, simplemente abre el archivo `frontend/index.html` en tu navegador, o utiliza un servidor local como Live Server en VS Code.

**Nota:** Si despliegas el backend en un servidor diferente, actualiza la `API_URL` en `frontend/js/config.js` con la URL de tu servidor.

## Uso

1. **Subir una canción:**
   - Ve a la sección "Subir canción"
   - Selecciona un archivo MP3 o WAV (máximo 50MB)
   - Completa la información (título, artista, género, descripción)
   - Haz clic en "Subir canción"

2. **Ver la biblioteca:**
   - Ve a la sección "Biblioteca"
   - Verás todas las canciones subidas
   - Puedes reproducir o descargar cada canción

3. **Reproductor:**
   - Haz clic en "Reproducir" en cualquier canción
   - El reproductor aparecerá en la parte inferior
   - Usa los controles nativos de HTML5 para reproducir, pausar, ajustar volumen, etc.

## API Endpoints

- `GET /api/songs` - Obtiene todas las canciones
- `GET /api/songs/<id>` - Obtiene una canción específica
- `POST /api/upload` - Sube una nueva canción
- `DELETE /api/songs/<id>` - Elimina una canción
- `GET /uploads/<filename>` - Accede a un archivo de audio
- `GET /api/health` - Verifica el estado del servidor

## Despliegue en GitHub Pages

El frontend está configurado para desplegarse automáticamente en GitHub Pages cuando se hace push a la rama `main`.

El workflow `.github/workflows/deploy-github-pages.yml` se encarga de:
- Tomar el contenido de la carpeta `frontend/`
- Desplegarlo en GitHub Pages

**Importante:** GitHub Pages solo aloja el frontend estático. El backend de Python/Flask debe ejecutarse en un servidor separado.

## Seguridad

- Validación de extensiones de archivo (solo MP3 y WAV)
- Límite de tamaño de archivo (50MB)
- Nombres de archivo seguros con UUID
- Prevención de sobreescritura de archivos
- CORS configurado para comunicación frontend-backend
- Sin ejecución de archivos subidos

## Tecnologías

- **Frontend:** HTML5, CSS3, JavaScript vanilla
- **Backend:** Python, Flask
- **Base de datos:** SQLite
- **Estilo:** Dark mode minimalista

## Licencia

Este proyecto es de código abierto y está disponible para uso personal y comercial.

## Soporte

Para problemas o preguntas, por favor abre un issue en el repositorio.
