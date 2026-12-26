# Vigía

Gestor de finanzas personales con captura por Telegram.

- **API** (`api/`): Python + FastAPI + PostgreSQL. Registra y lista gastos.
- **Lume** (`bot/`): bot de Telegram para apuntar los gastos. *Pendiente.*
- **Panel** (`web/`): React + TypeScript, instalable como PWA. *Pendiente.*

Estado: en desarrollo, v0.1.0 en camino.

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

Todavía no hay endpoints para crear usuarios ni categorías, así que los primeros se crean en la base de datos. Abre `psql`:

```bash
docker compose exec db sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
```

Pega esto y sal con `\q`:

```sql
WITH hogar AS (
    INSERT INTO homes (name) VALUES ('Mi hogar') RETURNING id
)
INSERT INTO users (name, home_id) SELECT 'Ana', id FROM hogar RETURNING id AS user_id;

INSERT INTO categories (name) VALUES ('Comida') RETURNING id AS category_id;
```

Usa en la petición los dos ids que te haya devuelto:

```bash
curl -X POST http://localhost:8080/expenses \
  -H "Content-Type: application/json" \
  -d '{"amount": 12.50, "currency": "EUR", "user_id": 1, "category_id": 1}'
```

## Endpoints

| Método | Ruta | Qué hace |
|---|---|---|
| `GET` | `/health` | Comprueba que la API responde |
| `POST` | `/expenses` | Registra un gasto |
| `GET` | `/expenses` | Lista los gastos, los más recientes primero |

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
