# Activity 2 – Cloud Computing

## Requirements

* Docker
* Docker Compose

## Setup

After cloning the repository, create the environment file:

```
cp .env_example .env
```

or on Windows PowerShell:

```
copy .env_example .env
```

## Run the project

Clone the repository:

```
git clone https://github.com/Butterich/Actividad_2_Cloud_Computing.git
cd Actividad_1_Cloud_Computing
```

Build the containers:

```
docker compose build
```

Run the backend:

```
docker compose up carlemany-backend
```

The API will be available at:

```
http://localhost:8000/docs
```

## Run formatter

```
docker compose run --rm formatter
```


## New Features 

This activity extends the API with authentication and file management.

### Authentication endpoints

* POST /authentication/register` – Register a new user
* POST /authentication/login` – Login and obtain a session token
* GET /authentication/introspect` – Validate a token
* POST /authentication/logout` – Logout and invalidate the token

### File management endpoints

All file endpoints require the "Auth" header with a valid token.

* GET /files` – List user files
* POST /files` – Create a new file
* GET /files/{id}` – Get file by ID
* PUT /files/{id}` – Update file content or name
* DELETE /files/{id}` – Delete a file
* POST /files/merge` – Merge two files into a new one



