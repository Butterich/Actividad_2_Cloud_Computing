from fastapi import APIRouter

router = APIRouter(prefix="/files", tags=["files"])


@router.get("")
def list_files():
    return {"status": "ok"}


@router.post("")
def create_file():
    return {"status": "ok"}


@router.get("/{id}")
def get_file(id: str):
    return {"status": "ok", "id": id}


@router.post("/{id}")
def update_file(id: str):
    return {"status": "ok", "id": id}


@router.delete("/{id}")
def delete_file(id: str):
    return {"status": "ok", "id": id}


@router.post("/merge")
def merge_files():
    return {"status": "ok"}
