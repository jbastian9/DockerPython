```
.
├── backend/                      # Backend con FastAPI
│   ├── alembic/
│   ├── app/
│   │   ├── api/
│   │   │   └── v1/
│   │   │       ├── controllers/   # Controladores API (un archivo por recurso)
│   │   │       └── routes/        # Rutas/endpoints API (un archivo por recurso)
│   │   ├── core/                  # Configuraciones centrales (settings, constantes)
│   │   ├── db/                    # Lógica y conexiones a base de datos
│   │   ├── models/                # Modelos ORM (ej. SQLAlchemy)
│   │   ├── schemas/               # Esquemas Pydantic para validación de datos
│   │   ├── services/              # Lógica de negocio y servicios auxiliares
│   │   ├── utils/                 # Utilidades y helpers comunes
│   │   └── main.py                # Entrada principal de la app FastAPI
│   ├── dockerfile                 # Imagen Docker backend
│   └── requirements.txt           # Dependencias Python backend
│
├── frontend/                     # Frontend con Vue 3 + Vite + Pinia
│   ├── public/                   # Archivos estáticos públicos (favicon, etc.)
│   ├── src/
│   │   ├── assets/               # Imágenes, estilos, recursos estáticos
│   │   ├── components/           # Componentes Vue reutilizables
│   │   ├── layouts/              # Layouts generales de la app
│   │   ├── pages/                # Vistas/páginas
│   │   ├── router/               # Configuración de rutas con Vue Router
│   │   ├── services/             # Servicios para consumo de APIs
│   │   ├── stores/               # Estado global con Pinia
│   │   ├── utils/                # Funciones y helpers reutilizables
│   │   ├── app.vue               # Componente raíz Vue
│   │   └── main.js               # Entrada principal Vue
│   ├── dockerfile                # Imagen Docker frontend
│   ├── package.json              # Dependencias y scripts frontend
│   └── vite.config.js            # Configuración Vite
│
├── .env                          # Variables de entorno globales
├── docker-compose.yml            # Orquestación de contenedores Docker
└── README.md                     # Documentación del proyecto
```
