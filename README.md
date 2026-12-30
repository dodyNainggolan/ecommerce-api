# E-Commerce REST API

Production-ready RESTful API for managing e-commerce product inventories and user authentication, built with **FastAPI**, **PostgreSQL (Neon)**, and **SQLAlchemy** using a clean layered architecture.

🚀 **Live Mini-Store Demo:** [dodynainggolan.pages.dev/ecommerce-demo.html](https://dodynainggolan.pages.dev/ecommerce-demo.html)  
📚 **Live Swagger Docs:** [ecommerce-api-nine-sooty.vercel.app/docs](https://ecommerce-api-nine-sooty.vercel.app/docs)  
💚 **Health Check:** [ecommerce-api-nine-sooty.vercel.app/health](https://ecommerce-api-nine-sooty.vercel.app/health)  
🌐 **Portfolio Hub:** [dodynainggolan.pages.dev](https://dodynainggolan.pages.dev)

---

## Key Features

- **User Authentication (JWT):** Secure registration (with duplicate email validation), password hashing via bcrypt, and OAuth2 Bearer token login.
- **Secured Product Inventory CRUD:** Create, read, update, and delete products (`sku`, `name`, `price`, `stock`) protected by JWT authentication.
- **Layered Architecture:** Clean separation of concerns across `routers/`, `services/`, `models/`, `schemas/`, `core/`, and `db/`.
- **Database Migrations & Automated Testing:** Schema versioning managed with **Alembic** and API tests powered by **Pytest**.
- **Interactive Documentation & Dark Mode:** Custom Swagger UI (`/docs`) with a Dark/Light mode toggle saved in `localStorage`.
- **Serverless Deployment & Health Check:** Deployed on **Vercel** with a lightweight `GET /health` endpoint (`SELECT 1`) kept warm via Cron-job.org.

---

## Main Endpoints

| Method   | Endpoint                 |  Auth  | Description                                               |
| :------- | :----------------------- | :----: | :-------------------------------------------------------- |
| `POST`   | `/register`              | Public | Register a new user account (`email`, `password`)         |
| `POST`   | `/login`                 | Public | Authenticate via OAuth2 form and receive JWT access token |
| `GET`    | `/products`              |  JWT   | Retrieve all products                                     |
| `POST`   | `/products`              |  JWT   | Create a new product (`sku`, `name`, `price`, `stock`)    |
| `GET`    | `/products/{product_id}` |  JWT   | Retrieve a single product by ID                           |
| `PUT`    | `/products/{product_id}` |  JWT   | Update an existing product                                |
| `DELETE` | `/products/{product_id}` |  JWT   | Delete a product                                          |
| `GET`    | `/health`                | Public | Check API and database connectivity                       |

---

## Preview Documentation

![Swagger UI API Specs 1](docs/swagger-screenshot1.png)
![Swagger UI API Specs 2](docs/swagger-screenshot2.png)

---

## Project Structure

```text
.
├── alembic/                 # Database migration scripts
├── app/
│   ├── core/                # Config, security (JWT/bcrypt), and dependencies
│   ├── db/                  # SQLAlchemy database session setup
│   ├── models/              # ORM database models
│   ├── routers/             # API route handlers (auth, products, health)
│   ├── schemas/             # Pydantic request/response schemas
│   ├── services/            # Business logic layer
│   └── main.py              # FastAPI app initialization & Swagger theme
├── docs/                    # Documentation screenshots
├── tests/                   # Automated API tests (Pytest)
├── alembic.ini
├── Dockerfile
├── requirements.txt
└── vercel.json
```

## Future Improvements

- Soft delete & account retention policy (`is_active`, `deleted_at`, and scheduled cleanup via cron job).
