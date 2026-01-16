from ..database import session_maker

class DatabaseUoW:
    def __init__(self, session_factory=session_maker):
        self.session_factory = session_factory 

    async def __aenter__(self):
        self._session = self.session_factory()
        return self

    async def __aexit__(self, *args):
        await self.rollback()
        await self._session.close()
    
    async def commit(self):
        await self._session.commit()
    
    async def rollback(self):
        await self._session.rollback()