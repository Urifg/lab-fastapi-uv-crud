import pytest 

@pytest.mark.asyncio
async def test_container_check(db_session):
    async with db_session.acquire() as conn:
        result = await conn.execute("SELECT * from users")
        
        assert result
