# URL Shortener Platform

A containerized URL shortener built with FastAPI, MySQL, Redis, Docker Compose, and Nginx.

## Architecture

Browser
   |
   v
Nginx :80
   |
   v
FastAPI Backend :8000
   |
   +------> Redis
   |        Cache
   |
   +------> MySQL
            Database

## Technologies

- Python
- FastAPI
- SQLAlchemy
- MySQL
- Redis
- Nginx
- Docker
- Docker Compose

## Features

- Create short URLs
- Redirect short URLs to original URLs
- MySQL persistent storage
- Redis caching
- Nginx reverse proxy
- Docker health checks
- Container recovery
- Persistent Docker volume

## Run the Project

Start all services:

```bash
sudo docker compose up -d
