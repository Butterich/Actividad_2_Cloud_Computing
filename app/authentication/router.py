from fastapi import APIRouter, HTTPException, Header
import uuid

router = APIRouter(prefix="/authentication", tags=["authentication"])

usuarios = {}
sesiones = {}
siguiente_id_externo = 1


@router.post("/register")
def register(datos: dict):
    global siguiente_id_externo

    email = datos.get("email")
    contrasena = datos.get("contrasena")
    nombre = datos.get("nombre")

    if not email or not contrasena or not nombre:
        raise HTTPException(status_code=400, detail="Faltan datos")

    if email in usuarios:
        raise HTTPException(status_code=409, detail="El usuario ya existe")

    usuarios[email] = {
        "id_externo": siguiente_id_externo,
        "email": email,
        "contrasena": contrasena,
        "nombre": nombre,
    }

    siguiente_id_externo = siguiente_id_externo + 1

    return {
        "mensaje": "Usuario registrado",
        "id_externo": usuarios[email]["id_externo"],
    }


@router.post("/login")
def login(datos: dict):
    email = datos.get("email")
    contrasena = datos.get("contrasena")

    if email not in usuarios:
        raise HTTPException(status_code=401, detail="Usuario no existe")

    usuario = usuarios[email]

    if usuario["contrasena"] != contrasena:
        raise HTTPException(status_code=401, detail="Contraseña incorrecta")

    token = str(uuid.uuid4())

    sesiones[token] = email

    return {
        "mensaje": "Login correcto",
        "token": token,
    }


@router.post("/logout")
def logout(Auth: str = Header(None)):
    if Auth is None:
        raise HTTPException(status_code=401, detail="Falta token")

    if Auth not in sesiones:
        raise HTTPException(status_code=401, detail="Token invalido")

    del sesiones[Auth]

    return {
        "mensaje": "Logout correcto"
    }


@router.get("/introspect")
def introspect(Auth: str = Header(None)):
    if Auth is None:
        raise HTTPException(status_code=401, detail="Falta token")

    if Auth not in sesiones:
        raise HTTPException(status_code=401, detail="Token invalido")

    email = sesiones[Auth]
    usuario = usuarios[email]

    return {
        "mensaje": "Token valido",
        "usuario": {
            "email": usuario["email"],
            "nombre": usuario["nombre"],
            "id_externo": usuario["id_externo"],
        },
    }