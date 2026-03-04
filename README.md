# Activity 1 – Cloud Computing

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
git clone https://github.com/Butterich/Actividad_1_Cloud_Computing.git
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


