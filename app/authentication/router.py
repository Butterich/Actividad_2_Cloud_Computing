from fastapi import APIRouter

router = APIRouter(prefix="/authentication", tags=["authentication"])


@router.post("/register")
def register():
    return {"status": "ok"}


@router.post("/login")
def login():
    return {"status": "ok"}


@router.post("/logout")
def logout():
    return {"status": "ok"}


@router.get("/introspect")
def introspect():
    return {"status": "ok"}
