# Neon-Dream
Ecommerce Website, Client site + Server site

## Description
A full-stack ecommerce project consisting of separate client and server applications. Provides product browsing, cart, checkout, and administrative interfaces with a REST API backend.

## Features
- Product listing, search, filtering
- Shopping cart and checkout workflow
- User authentication and profiles
- Admin dashboard for product and order management
- RESTful API with pagination and filtering
- Responsive UI and client-side validation

## Tech stack
- Frontend: React (or Vue), modern JS/TS, CSS framework (Tailwind/Bootstrap)
- Backend: Django + Django REST Framework
- Database: PostgreSQL (or SQLite for local dev)
- Optional: Redis for caching, Celery for background tasks
- Dev tooling: Docker, Docker Compose

## Quick start (development)
1. Clone the repo
2. Server
    - python -m venv .venv && source .venv/bin/activate
    - pip install -r requirements.txt
    - cp .env.example .env && edit .env
    - python manage.py migrate
    - python manage.py createsuperuser
    - python manage.py runserver
3. Client
    - cd client
    - npm install
    - npm run dev

## Configuration
- Store secrets in environment variables (.env)
  - DATABASE_URL, SECRET_KEY, DEBUG
  - PAYMENT_PROVIDER_* (if applicable)
- Example:
  - DATABASE_URL=postgres://user:pass@localhost:5432/neondream
  - SECRET_KEY=your-secret-key
  - DEBUG=True

## Running with Docker
- docker-compose up --build
- Services: web (Django), db (Postgres), client (frontend), redis (optional)

## Testing
- Server: pytest
- Client: npm test

## Contributing
- Fork, create feature branch, open a PR
- Keep commits small and focused
- Run linters and tests before submitting

## License
MIT

## Contact
Open an issue for bugs or feature requests.