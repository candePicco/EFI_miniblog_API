# EFI Segunda Etapa - miniBlog API (Candela)

API REST basada en Flask que implementa un sistema de miniBlog con autenticación JWT y control de acceso por roles (user, moderator, admin). Cumple con los requisitos del enunciado de la segunda etapa del EFI de Programación Python 1. fileciteturn2file0

## Tecnologías

- Python 3.x
- Flask
- Flask SQLAlchemy
- Flask Migrate
- Flask JWT Extended
- Marshmallow
- MySQL (MariaDB / XAMPP)

## Instalación

```bash
# Crear entorno virtual (opcional)
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

Configura la variable de entorno `DATABASE_URL` si querés cambiar la conexión por defecto:

```bash
export DATABASE_URL="mysql+pymysql://root:@localhost/miniBlog_api"
```

## Ejecutar

```bash
flask --app app:create_app run --debug
```

La API estará disponible en:

```
GET http://localhost:5000/
```

## Endpoints principales

### Autenticación

- `POST /api/register`
- `POST /api/login`

### Posts

- `GET /api/posts`
- `GET /api/posts/<id>`
- `POST /api/posts`
- `PUT /api/posts/<id>`
- `DELETE /api/posts/<id>`

### Comentarios

- `GET /api/posts/<id>/comments`
- `POST /api/posts/<id>/comments`
- `DELETE /api/comments/<id>`

### Categorías

- `GET /api/categories`
- `GET /api/categories/<id>`
- `POST /api/categories`
- `PUT /api/categories/<id>`
- `DELETE /api/categories/<id>`

### Usuarios (solo admin)

- `GET /api/users`
- `GET /api/users/<id>`
- `DELETE /api/users/<id>`
- `PATCH /api/users/<id>/role`

### Estadísticas

- `GET /api/stats`

## Roles y permisos (resumen)

- **user**: crear posts propios, comentar, editar/eliminar sus posts y comentarios.
- **moderator**: además puede eliminar cualquier comentario, editar categorías, ver estadísticas básicas.
- **admin**: todo lo anterior + eliminar cualquier post, crear/editar/eliminar categorías, gestionar usuarios, ver estadísticas completas. fileciteturn2file0

## Pruebas con Thunder Client / Postman

1. Registrar usuario (`/api/register`).
2. Hacer login (`/api/login`) y copiar el `access_token`.
3. En cada request protegida, agregar header:

```
Authorization: Bearer <token>
```
