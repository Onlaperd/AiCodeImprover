from fastapi import APIRouter
from app.repository.session import SessionDAO

session_router = APIRouter(prefix="/sessions", tags=["sessions"])
dao = SessionDAO()

@session_router.get("/get-all")
async def get_sessions():
    session_ids = await dao.get_all_session_ids()
    return {"sessions": session_ids}

@session_router.get("/get")
async def get_session(session_id: str):
    session = await dao.get_session_by_id(session_id)
    if not session:
        return {"detail": "Session not found"}
    return {"session": session}