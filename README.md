# Career Guidance Platform (CGP)

A Flask-based web platform that helps students explore career paths, connect with mentors, and access guidance resources.

## Tech Stack
- **Backend:** Python Flask 3.0
- **Database:** SQLAlchemy (SQLite/MySQL)
- **Containerization:** Docker + Docker Compose

## Features
- User authentication (students & mentors)
- Career exploration dashboard
- Mentor matching & messaging
- Admin management panel

## Quick Start

```bash
docker compose up -d --build
```

Then open: http://localhost:5050

## Environment Variables

Copy `.env.example` to `.env` and set your values:

```bash
cp .env.example .env
```

| Variable | Description |
|----------|-------------|
| SECRET_KEY | Flask session secret key |

## Project Structure
