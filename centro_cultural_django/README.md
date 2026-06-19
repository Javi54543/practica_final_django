# Plataforma de Gestión de Actividades para un Centro Cultural

Proyecto Django preparado como entrega final. Incluye modelos, relaciones, vistas, formularios, templates, filtros y endpoints CRUD.

## Instalación

```bash
python -m venv venv
venv\Scripts\activate   # Windows
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Después se accede desde el navegador a `http://127.0.0.1:8000/`.

## Funcionalidades incluidas

- Gestión CRUD de actividades, usuarios inscritos, monitores y salas.
- Relación N a N entre actividades y usuarios inscritos.
- Relación 1 a N entre monitor y actividades.
- Relación N a N entre actividades y salas secundarias.
- Relación 1 a 1 entre sala y responsable técnico.
- Filtros en actividades por tipo y monitor.
- Filtro de usuarios por actividad.
- Inscripción y cancelación de usuarios en actividades.
- Templates con navegación básica y diseño CSS.

## Endpoints principales

- `/actividades/`
- `/actividades/nueva/`
- `/actividades/<id>/`
- `/actividades/<id>/editar/`
- `/actividades/<id>/eliminar/`
- `/usuarios/`
- `/monitores/`
- `/salas/`
- `/actividades/<id>/inscripciones/`
- `/actividades/<id>/inscribir/`
