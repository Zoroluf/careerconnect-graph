import os
from contextlib import contextmanager
from typing import Iterator

from dotenv import load_dotenv
from neo4j import GraphDatabase, exceptions

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))


class DatabaseConnectionError(RuntimeError):
    """Raised when the graph database cannot be reached."""


class UserNotFoundError(ValueError):
    """Raised when a requested person is not present in the database."""


class ValidationError(ValueError):
    """Raised when the request is valid syntactically but invalid semantically."""


def get_driver():
    """Create a reusable Neo4j-compatible driver from environment variables."""
    uri = os.getenv("COGNODB_URI")
    user = os.getenv("COGNODB_USER")
    password = os.getenv("COGNODB_PASSWORD")

    if not uri or not user or not password:
        raise DatabaseConnectionError(
            "Missing COGNODB_URI, COGNODB_USER, or COGNODB_PASSWORD in environment"
        )

    try:
        driver = GraphDatabase.driver(uri, auth=(user, password))
        driver.verify_connectivity()
        return driver
    except exceptions.ServiceUnavailable as exc:
        raise DatabaseConnectionError(
            "Unable to connect to CognoDB. Please verify the database URI and availability."
        ) from exc
    except exceptions.AuthError as exc:
        raise DatabaseConnectionError("Authentication failed. Please check your CognoDB credentials.") from exc
    except Exception as exc:
        raise DatabaseConnectionError("An unexpected error occurred while connecting to CognoDB") from exc


@contextmanager
def get_session() -> Iterator:
    """Yield a Neo4j session and close it after use."""
    driver = get_driver()
    session = driver.session()
    try:
        yield session
    finally:
        session.close()
        driver.close()
