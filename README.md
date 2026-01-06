# RestAPIForHigh-loadQueries

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Postgres](https://img.shields.io/badge/postgres-%23316192.svg?style=for-the-badge&logo=postgresql&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Redis](https://img.shields.io/badge/redis-%23DD0031.svg?style=for-the-badge&logo=redis&logoColor=white)

---
## About

A real-time leaderboard system built with FastAPI and Redis, 
featuring user authentication, score submissions, live updates, and pagination. 
This project demonstrates efficient leaderboard management using Redis sorted 
sets and provides REST API endpoints for easy integration.

---

## Features

* **User Authentication**: Secure user registration and login.
* **Score Submission**: Users can submit scores for different games or activities.
* **Real-Time Leaderboard**: Displays the top users with live updates.
* **Pagination**: Leaderboard results are paginated for better readability.
* **REST API**: Endpoints for submitting scores and retrieving leaderboard data.

---

# Project URL

https://roadmap.sh/projects/realtime-leaderboard-system

---

## Rest API Structure

The web application consists of 3 modules:
* **Auth** - login and logout
* **Rating** - work with leader-board
* **User** - register new account

![](data/RestAPI.png)

### Auth

* **POST /api/v1/auth/login**  
* **GET /api/v1/auth/logout**

### User

* **POST /api/v1/user/register** - register new user

### Rating

* **POST /api/v1/rating/** - add score in the leader-board
* **GET /api/v1/rating/** - select score (supports pagination)
* **GET /api/v1/rating/categories** - select leader-board games

---

## Auth structure

For auth using simple implementation of **OAuth 2.0** authorization. 

The application creates two jwt tokens - **access_token** and **refresh_token** at login. 
The access token is sent to the user in the response body and subsequently accepted 
in the header **HTTPBearer  (http, Bearer)**. The refresh token is placed 
in cookies and retrieved by the application itself, without additional interactions with it.
The access token is given in the header when updating, 
The refresh token is placed in cookies when updating.

---

## Database

The leader-board use **Postgres** as a database to store information about users.
**Alembic** is used for migrations. They must be completed before using the application. 
This is done automatically when the application is launched in a separate docker container.

**Redis** is used to work with real-time data. It is located in a separate container 
and does not require any additional settings before lifting.

---

# Deploy

1. **Clone the repository:** 
```
git clone 
```
2. **Create `.env` file**
```
#.env

POSTGRES_DB=
POSTGRES_USER=
POSTGRES_PASSWORD=

REDIS_USERNAME=
REDIS_PASSWORD=
```

```
#.env.backend

DB_PORT=
DB_NAME=
DB_USER=
DB_PASS=

ACCESS_TOKEN_EXPIRE_MINUTES=
REFRESH_TOKEN_EXPIRE_DAYS=

PRIVATE_KEY=
PUBLIC_KEY=

#REDIS_HOST=
REDIS_PORT=
REDIS_USER=
REDIS_PASSWORD=
```

```
#.env.migration

DB_PORT=
DB_NAME=
DB_USER=
DB_PASS=

LOGIN=
PASSWORD=
EMAIL=
ROLE=
```
3. **Create dir `storage`**
```
mkdir storage
```
4. **Create `pem` keys in dir `storage` - `private.pem` and `public.pem`**

5. **Run docker-compose**
```
docker-compose up -d --build
```

## Usage 

Visit http://localhost:8000/docs to use Swagger for using APP.
