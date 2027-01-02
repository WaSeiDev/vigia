# Vigía

Gestor de finanzas personales con captura por Telegram.

- **API** (`api/`): Python + FastAPI + PostgreSQL. Gestiona gastos, categorías y usuarios.
- **Lume** (`bot/`): bot de Telegram para apuntar los gastos. *Pendiente.*
- **Panel** (`web/`): React + TypeScript, instalable como PWA. *Pendiente.*

Estado: en desarrollo, última versión v0.2.0.

## Cómo empezar

Necesitas [Git](https://git-scm.com/) y [Docker](https://docs.docker.com/get-docker/) con Docker Compose.

**1. Clona el repositorio**

```bash
git clone https://github.com/WaSeiDev/vigia.git
cd vigia
```

**2. Crea tu archivo `.env`**

```bash
cp .env.example .env
```

Cambia `POSTGRES_PASSWORD`. `TELEGRAM_BOT_TOKEN` puede quedarse vacío.

**3. Arranca los contenedores**

```bash
docker compose up -d --build --wait
```

**4. Crea las tablas**

```bash
docker compose exec api alembic upgrade head
```

**5. Compruébalo**

```bash
curl http://localhost:8080/health
```

Debe responder `{"message":"Hello World"}`. La documentación interactiva está en <http://localhost:8080/docs>.

## Registrar un gasto

Todavía no hay endpoint para crear hogares, así que el primero se crea en la base de datos. Abre `psql`:

```bash
docker compose exec db sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
```

Pega esto y sal con `\q`:

```sql
INSERT INTO homes (name) VALUES ('Mi hogar') RETURNING id;
```

Con ese hogar ya puedes crear el resto desde la API. En cada respuesta verás el `id` que necesitas en el siguiente paso (aquí se supone que son `1`).

**1. Crea un usuario**

```bash
curl -X POST http://localhost:8080/users \
  -H "Content-Type: application/json" \
  -d '{"name": "Ana", "home_id": 1}'
```

**2. Crea una categoría**

```bash
curl -X POST http://localhost:8080/categories \
  -H "Content-Type: application/json" \
  -d '{"name": "Comida", "home_id": 1}'
```

**3. Registra el gasto**

```bash
curl -X POST http://localhost:8080/expenses \
  -H "Content-Type: application/json" \
  -d '{"amount": 12.50, "currency": "EUR", "user_id": 1, "category_id": 1}'
```

**4. Consulta los gastos de ese usuario**

```bash
curl "http://localhost:8080/expenses?user_id=1"
```

## Endpoints

| Método | Ruta | Qué hace |
|---|---|---|
| `GET` | `/health` | Comprueba que la API responde |
| `POST` | `/expenses` | Registra un gasto |
| `GET` | `/expenses` | Lista los gastos, los más recientes primero. Con `?user_id=N` solo los de ese usuario |
| `POST` | `/categories` | Crea una categoría. Devuelve `409` si el nombre ya existe en el mismo hogar |
| `GET` | `/categories` | Lista las categorías por nombre |
| `POST` | `/users` | Crea un usuario. Devuelve `404` si el hogar no existe y `409` si el `telegram_id` ya está en uso |
| `GET` | `/users` | Lista los usuarios por nombre |

## Tests

Los tests usan su propia base de datos, `vigia_test`. Créala una sola vez:

```bash
docker compose exec db sh -c 'createdb -U "$POSTGRES_USER" vigia_test'
```

Y ejecútalos:

```bash
docker compose exec api pytest
```

GitHub Actions los ejecuta también en cada pull request.

## Parar el proyecto

```bash
docker compose down
```

Con `docker compose down -v` se borran además los volúmenes, **incluidos todos los datos**.
