import aiosqlite

from google.adk.sessions.database_session_service import DatabaseSessionService

from app.core.config import settings

USER_ID = "default_user"

class SessionDAO:
    def __init__(self):
        self.session_service = DatabaseSessionService(db_url=settings.sqlite_db_path)
        self.db_url = settings.sqlite_db_path
        self.user_id = USER_ID
        self.app_name = "agents"



    async def get_all_session_ids(self) -> list[str]:
        return await self.session_service.list_sessions(
            app_name=self.app_name,
            user_id=self.user_id
        )

    async def get_session_by_id(self, session_id: str):
        return await self.session_service.get_session(
            app_name=self.app_name,
            user_id=self.user_id,
            session_id=session_id
        )

