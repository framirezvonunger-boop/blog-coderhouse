
# Nuestro Blog

### Proyecto final de Python — Coderhouse

## 1. Descripción del proyecto

Nuestro Blog es una aplicación web desarrollada con Python y Django que permite compartir ideas, conocimientos y experiencias mediante la creación y gestión de publicaciones.

El proyecto integra los conocimientos adquiridos durante el curso de Python, aplicando conceptos de desarrollo web, bases de datos, programación orientada a objetos, autenticación de usuarios, seguridad y control de versiones.

La aplicación cuenta con una interfaz personalizada en modo oscuro, diseñada para ofrecer una experiencia de navegación clara, intuitiva y adaptable a diferentes dispositivos.

## 2. Objetivos

- Desarrollar una aplicación web funcional utilizando Django.
- Implementar operaciones CRUD desde la interfaz web.
- Gestionar usuarios, autenticación y permisos de acceso.
- Incorporar la carga y visualización de imágenes.
- Aplicar buenas prácticas de organización y seguridad.
- Facilitar la instalación y ejecución del proyecto por terceros.

## 3. Tecnologías utilizadas

| Tecnología | Versión o descripción |
|---|---|
| Python | 3.14.7 |
| Django | 5.2.19 |
| Pillow | 13.0.0 |
| python-decouple | 3.8 |
| SQLite | Base de datos |
| HTML5 | Estructura de las páginas |
| CSS3 | Diseño visual y responsivo |
| Django Templates | Sistema de plantillas |
| Git | Control de versiones |
| GitHub | Repositorio del proyecto |
| Visual Studio Code | Entorno de desarrollo |

## 4. Funcionalidades principales

### Gestión de publicaciones

- Listado de publicaciones ordenadas por fecha de creación.
- Visualización del detalle de cada publicación.
- Creación de publicaciones.
- Edición de publicaciones propias.
- Eliminación de publicaciones propias con confirmación previa.
- Carga opcional de imágenes.
- Visualización de publicaciones sin imagen.
- Identificación del autor y fecha de publicación.

### Gestión de usuarios

- Registro de nuevos usuarios.
- Inicio y cierre de sesión.
- Consulta del perfil personal.
- Edición de información personal.
- Cambio de contraseña.
- Visualización de la cantidad de publicaciones realizadas.

### Seguridad y permisos

- Autenticación mediante el sistema de usuarios de Django.
- Protección de rutas mediante autenticación.
- Restricción de edición y eliminación al autor de cada publicación.
- Protección CSRF en formularios.
- Validación de contraseñas.
- Gestión de configuraciones privadas mediante variables de entorno.

### Diseño e interfaz

- Diseño personalizado en modo oscuro.
- Navegación diferenciada según el estado de autenticación.
- Tarjetas de publicaciones.
- Formularios con mensajes de validación.
- Página Acerca de mí.
- Herencia de plantillas HTML.
- Diseño adaptable a computadores, tablets y dispositivos móviles.

## 5. Estructura del proyecto

```text
blog_coderhouse/
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── posts/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── static/
│   └── css/
│       └── styles.css
├── templates/
│   ├── posts/
│   ├── registration/
│   └── base.html
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## 6. Instalación y configuración

### 6.1. Requisitos previos

- Python 3.14.7 (versión utilizada durante el desarrollo).
- Git.
- Conexión a Internet para descargar las dependencias.
- Un navegador web.

### 6.2. Clonar el repositorio

```bash
git clone https://github.com/framirezvonunger-boop/blog-coderhouse.git
cd blog-coderhouse
```

### 6.3. Crear el entorno virtual

```bash
python -m venv .venv
```

### 6.4. Activar el entorno virtual

En Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source .venv/bin/activate
```

### 6.5. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 6.6. Configurar las variables de entorno

Crear un archivo `.env` a partir de `.env.example`.

En Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

En Linux o macOS:

```bash
cp .env.example .env
```

Generar una clave secreta propia mediante el siguiente comando:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Abrir el archivo `.env` y reemplazar el valor de ejemplo de `SECRET_KEY` por la clave generada.

La configuración para el entorno de desarrollo local debe contener:

```env
SECRET_KEY='reemplazar_por_la_clave_generada'
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

El archivo `.env` es privado y no debe publicarse en GitHub.

### 6.7. Aplicar las migraciones

```bash
python manage.py migrate
```

Este comando crea la base de datos SQLite y las tablas necesarias para el funcionamiento del proyecto.

### 6.8. Crear un superusuario (opcional)

Para acceder al panel administrativo de Django:

```bash
python manage.py createsuperuser
```

Completar los datos solicitados en la terminal.

No es necesario crear un superusuario para utilizar las funcionalidades normales del blog.

### 6.9. Comprobar la configuración

```bash
python manage.py check
```

### 6.10. Iniciar el servidor

```bash
python manage.py runserver
```

Abrir en el navegador:

- Blog: http://127.0.0.1:8000/
- Administración: http://127.0.0.1:8000/admin/

Para detener el servidor, presionar Ctrl + C en la terminal.

## 7. Guía de uso y evaluación

La base de datos y las imágenes de prueba no se incluyen en el repositorio. Por lo tanto, una instalación nueva comienza sin usuarios ni publicaciones.

Para comprobar las funcionalidades del proyecto:

1. Acceder a la página principal.
2. Registrar un nuevo usuario.
3. Iniciar sesión con el usuario creado.
4. Seleccionar Crear publicación.
5. Completar el título, subtítulo y contenido.
6. Incorporar opcionalmente una imagen JPG o PNG.
7. Guardar y comprobar el detalle de la publicación.
8. Editar la publicación y verificar los cambios.
9. Crear una segunda publicación sin imagen.
10. Comprobar que ambas publicaciones se visualizan correctamente.
11. Acceder al perfil y actualizar la información personal.
12. Cambiar la contraseña y verificar el inicio de sesión.
13. Eliminar una publicación mediante la pantalla de confirmación.
14. Cerrar sesión y comprobar la navegación pública.

Para verificar los permisos de autoría, registrar un segundo usuario e intentar acceder a las rutas de edición y eliminación de una publicación creada por el primer usuario.

El sistema debe impedir estas operaciones y devolver un error 403.

Asimismo, un visitante sin sesión iniciada debe ser redirigido al inicio de sesión cuando intente acceder a una ruta protegida.

## 8. Rutas principales

| Ruta | Funcionalidad |
|---|---|
| `/` | Página principal |
| `/about/` | Acerca de mí |
| `/posts/crear/` | Crear publicación |
| `/posts/<id>/` | Detalle de publicación |
| `/posts/<id>/editar/` | Editar publicación |
| `/posts/<id>/eliminar/` | Eliminar publicación |
| `/accounts/registro/` | Registro de usuarios |
| `/accounts/login/` | Inicio de sesión |
| `/accounts/perfil/` | Perfil personal |
| `/accounts/perfil/editar/` | Editar perfil |
| `/accounts/password_change/` | Cambiar contraseña |
| `/admin/` | Administración de Django |

## 9. Validaciones realizadas

Durante el desarrollo se realizaron pruebas manuales de:

- Creación, lectura, edición y eliminación de publicaciones.
- Carga de imágenes y publicaciones sin imagen.
- Validación de formularios.
- Registro, inicio y cierre de sesión.
- Edición del perfil y cambio de contraseña.
- Protección de rutas para visitantes anónimos.
- Restricción de edición y eliminación de publicaciones ajenas.
- Consistencia de modelos y migraciones.
- Compatibilidad de dependencias.
- Diseño responsivo en diferentes resoluciones.

Resoluciones móviles y tablet comprobadas:

- 320 × 568 px.
- 390 × 844 px.
- 768 × 1024 px.

## 10. Consideraciones de seguridad

El proyecto está configurado para su ejecución en un entorno de desarrollo local con fines académicos.

Las credenciales se administran mediante variables de entorno y los archivos privados se excluyen del repositorio mediante `.gitignore`.

Para un futuro despliegue en producción será necesario:

- Desactivar DEBUG.
- Configurar los dominios autorizados.
- Implementar HTTPS.
- Configurar la redirección segura hacia HTTPS.
- Habilitar cookies seguras de sesión y CSRF.
- Evaluar y configurar HSTS.
- Utilizar un servidor adecuado para producción.
- Configurar el almacenamiento de archivos estáticos y multimedia.

El servidor de desarrollo de Django no está destinado a entornos de producción.

## 11. Control de versiones

El proyecto fue desarrollado de manera incremental utilizando Git y GitHub.

El historial de commits documenta la incorporación de funcionalidades, autenticación, gestión de publicaciones, herencia de plantillas, mejoras visuales y preparación de la entrega final.

## 12. Autora

**Francisca Ramírez von Unger**

Ingeniera en Administración, mención Finanzas.

Proyecto final del curso de Python — Coderhouse.

Chile, 2026.

GitHub: https://github.com/framirezvonunger-boop

---

Nuestro Blog — Un espacio para compartir ideas y conocimientos.

Desarrollado con Python y Django.
