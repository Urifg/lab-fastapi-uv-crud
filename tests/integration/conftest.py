import pytest_asyncio as pytest
import asyncpg
import os


from testcontainers.postgres import PostgresContainer


@pytest.fixture(scope="session")
def db():
    with PostgresContainer("postgres:16") as container:
        os.environ["DATABASE_URL"] = (
            f"postgresql+psycopg://{container.username}:"
            f"{container.password}@"
            f"{container.get_container_host_ip()}:"
            f"{container.get_exposed_port(5432)}/"
            f"{container.dbname}"
        )

        yield container

@pytest.fixture(scope="session", autouse=True)
def migrated_db(db):
    # Run Alembic migrations in-process
    from alembic.config import Config
    from alembic import command

    alembic_cfg = Config("alembic.ini")
    command.upgrade(alembic_cfg, "head")

@pytest.fixture
async def db_session(db):
    pool = await asyncpg.create_pool(
        host=db.get_container_host_ip(),
        port=db.get_exposed_port(5432),
        user=db.username,
        password=db.password,
        database= db.dbname
    )

    yield pool

    await pool.close()