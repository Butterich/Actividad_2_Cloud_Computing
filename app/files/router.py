from fastapi import APIRouter, HTTPException, Header

from app.authentication.router import sesiones, usuarios

router = APIRouter(prefix="/files", tags=["files"])

archivos = {}
siguiente_id_archivo = 1


@router.get("")
def list_files(Auth: str = Header(None)):
    if Auth is None:
        raise HTTPException(status_code=401,
                             detail="Falta token")

    if Auth not in sesiones:
        raise HTTPException(status_code=401, 
                            detail="Token invalido")

    email = sesiones[Auth]
    usuario = usuarios[email]

    lista_archivos = []

    for id_archivo in archivos:
        archivo = archivos[id_archivo]

        if archivo["id_usuario"] == usuario["id_externo"]:
            lista_archivos.append(archivo)

    return {"archivos": lista_archivos}


@router.post("")
def create_file(datos: dict, Auth: str = Header(None)):
    global siguiente_id_archivo

    if Auth is None:
        raise HTTPException(status_code=401, 
                            detail="Falta token")

    if Auth not in sesiones:
        raise HTTPException(status_code=401, 
                            detail="Token invalido")

    email = sesiones[Auth]
    usuario = usuarios[email]

    nombre = datos.get("nombre")
    contenido = datos.get("contenido")

    if not nombre:
        raise HTTPException(status_code=400, 
                            detail="Falta nombre")

    if contenido is None:
        raise HTTPException(status_code=400, 
                            detail="Falta contenido")

    archivos[siguiente_id_archivo] = {
        "id": siguiente_id_archivo,
        "nombre": nombre,
        "contenido": contenido,
        "id_usuario": usuario["id_externo"],
    }

    archivo_creado = archivos[siguiente_id_archivo]
    siguiente_id_archivo = siguiente_id_archivo + 1

    return {
        "mensaje": "Archivo creado",
        "archivo": archivo_creado
    }


@router.get("/{id}")
def get_file(id: str, Auth: str = Header(None)):
    if Auth is None:
        raise HTTPException(status_code=401, 
                            detail="Falta token")

    if Auth not in sesiones:
        raise HTTPException(status_code=401, 
                            detail="Token invalido")

    try:
        id_archivo = int(id)
    except:
        raise HTTPException(status_code=400, 
                            detail="Id invalido")

    if id_archivo not in archivos:
        raise HTTPException(status_code=404, 
                            detail="Archivo no existe")

    email = sesiones[Auth]
    usuario = usuarios[email]
    archivo = archivos[id_archivo]

    if archivo["id_usuario"] != usuario["id_externo"]:
        raise HTTPException(status_code=403, 
                            detail="No tienes permiso")

    return archivo


@router.put("/{id}") #He cambiado post por put para arreglar el problema en merge
def update_file(id: str, datos: dict, Auth: str = Header(None)):
    if Auth is None:
        raise HTTPException(status_code=401, 
                            detail="Falta token")

    if Auth not in sesiones:
        raise HTTPException(status_code=401, 
                            detail="Token invalido")

    try:
        id_archivo = int(id)
    except:
        raise HTTPException(status_code=400, 
                            detail="Id invalido")

    if id_archivo not in archivos:
        raise HTTPException(status_code=404, 
                            detail="Archivo no existe")

    email = sesiones[Auth]
    usuario = usuarios[email]
    archivo = archivos[id_archivo]

    if archivo["id_usuario"] != usuario["id_externo"]:
        raise HTTPException(status_code=403, 
                            detail="No tienes permiso")

    nombre = datos.get("nombre")
    contenido = datos.get("contenido")

    if nombre is not None:
        archivo["nombre"] = nombre

    if contenido is not None:
        archivo["contenido"] = contenido

    return {
        "mensaje": "Archivo actualizado",
        "archivo": archivo
    }


@router.delete("/{id}")
def delete_file(id: str, Auth: str = Header(None)):
    if Auth is None:
        raise HTTPException(status_code=401, 
                            detail="Falta token")

    if Auth not in sesiones:
        raise HTTPException(status_code=401, 
                            detail="Token invalido")

    try:
        id_archivo = int(id)
    except:
        raise HTTPException(status_code=400, 
                            detail="Id invalido")

    if id_archivo not in archivos:
        raise HTTPException(status_code=404, 
                            detail="Archivo no existe")

    email = sesiones[Auth]
    usuario = usuarios[email]
    archivo = archivos[id_archivo]

    if archivo["id_usuario"] != usuario["id_externo"]:
        raise HTTPException(status_code=403, 
                            detail="No tienes permiso")

    del archivos[id_archivo]

    return {"mensaje": "Archivo eliminado"}


@router.post("/merge")
def merge_files(datos: dict, Auth: str = Header(None)):
    global siguiente_id_archivo

    if Auth is None:
        raise HTTPException(status_code=401, 
                            detail="Falta token")

    if Auth not in sesiones:
        raise HTTPException(status_code=401, 
                            detail="Token invalido")

    id_1 = datos.get("id_1")
    id_2 = datos.get("id_2")
    nombre = datos.get("nombre")

    if id_1 is None or id_2 is None:
        raise HTTPException(status_code=400, 
                            detail="Faltan ids")

    if not nombre:
        raise HTTPException(status_code=400, 
                            detail="Falta nombre")

    try:
        id_1 = int(id_1)
        id_2 = int(id_2)
    except:
        raise HTTPException(status_code=400, 
                            detail="Ids invalidos")

    if id_1 not in archivos:
        raise HTTPException(status_code=404, 
                            detail="Archivo 1 no existe")

    if id_2 not in archivos:
        raise HTTPException(status_code=404, 
                            detail="Archivo 2 no existe")

    email = sesiones[Auth]
    usuario = usuarios[email]

    archivo_1 = archivos[id_1]
    archivo_2 = archivos[id_2]

    if archivo_1["id_usuario"] != usuario["id_externo"]:
        raise HTTPException(status_code=403, 
                            detail="No tienes permiso sobre el archivo 1")

    if archivo_2["id_usuario"] != usuario["id_externo"]:
        raise HTTPException(status_code=403, 
                            detail="No tienes permiso sobre el archivo 2")

    contenido_nuevo = str(archivo_1["contenido"]) + str(archivo_2["contenido"])

    archivos[siguiente_id_archivo] = {
        "id": siguiente_id_archivo,
        "nombre": nombre,
        "contenido": contenido_nuevo,
        "id_usuario": usuario["id_externo"],
    }

    archivo_creado = archivos[siguiente_id_archivo]
    siguiente_id_archivo = siguiente_id_archivo + 1

    return {
        "mensaje": "Archivos fusionados",
        "archivo": archivo_creado
    }