import os
from typing import Optional

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

from db import DatabaseConnectionError, UserNotFoundError, ValidationError, get_session

DEMO_DATA = {
    "dashboard": {
        "total_people": 30,
        "total_companies": 10,
        "total_skills": 20,
        "total_projects": 10,
        "total_connections": 45,
    },
    "people": [
        {"id": "person-1", "name": "Ava Patel", "email": "ava.patel@northstar.dev", "location": "Seattle"},
        {"id": "person-2", "name": "Liam Chen", "email": "liam.chen@northstar.dev", "location": "Austin"},
        {"id": "person-3", "name": "Maya Rodriguez", "email": "maya.rodriguez@vertex.ai", "location": "Chicago"},
    ],
    "profiles": {
        "Ava Patel": {
            "profile": {"name": "Ava Patel", "email": "ava.patel@northstar.dev", "location": "Seattle"},
            "company": {"name": "Northstar Labs", "industry": "AI Research"},
            "skills": ["Python", "FastAPI", "Graph Databases"],
            "projects": ["Skill Graph Explorer", "Knowledge Network"],
            "direct_connections": ["Liam Chen", "Maya Rodriguez"],
        },
        "Liam Chen": {
            "profile": {"name": "Liam Chen", "email": "liam.chen@northstar.dev", "location": "Austin"},
            "company": {"name": "Vertex Dynamics", "industry": "Cloud Infrastructure"},
            "skills": ["React", "TypeScript", "System Design"],
            "projects": ["Referral Intelligence"],
            "direct_connections": ["Ava Patel", "Sofia Kim"],
        },
    },
    "referrals": {
        "Ava Patel": [
            {"contact_name": "Liam Chen", "company_name": "Vertex Dynamics"},
            {"contact_name": "Maya Rodriguez", "company_name": "Summit Analytics"},
        ]
    },
    "paths": {
        "Ava Patel": {"Lily Foster": ["Ava Patel", "Liam Chen", "Lily Foster"]}
    },
    "recommendations": {
        "Ava Patel": [
            {"name": "Liam Chen", "location": "Austin", "mutual_connection": "Maya Rodriguez", "shared_skills": ["Python"], "shared_projects": ["Skill Graph Explorer"], "reason": "Mutual connection and shared background"}
        ]
    },
}


def _get_demo_payload():
    return DEMO_DATA


def _safe_session_wrapper():
    try:
        with get_session() as session:
            yield session
    except DatabaseConnectionError:
        raise
from queries import (
    DASHBOARD_COMPANIES_QUERY,
    DASHBOARD_CONNECTIONS_QUERY,
    DASHBOARD_PEOPLE_QUERY,
    DASHBOARD_PROJECTS_QUERY,
    DASHBOARD_SKILLS_QUERY,
    GET_ALL_PEOPLE_QUERY,
    GET_PERSON_PROFILE_QUERY,
    GET_RECOMMENDED_CONNECTIONS_QUERY,
    GET_REFERRALS_QUERY,
    GET_SHORTEST_PATH_QUERY,
)

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

app = FastAPI(title="CareerConnect Graph API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/dashboard")
def get_dashboard():
    """Return aggregate network statistics."""
    try:
        with get_session() as session:
            people = list(session.run(DASHBOARD_PEOPLE_QUERY))
            companies = list(session.run(DASHBOARD_COMPANIES_QUERY))
            skills = list(session.run(DASHBOARD_SKILLS_QUERY))
            projects = list(session.run(DASHBOARD_PROJECTS_QUERY))
            connections = list(session.run(DASHBOARD_CONNECTIONS_QUERY))

        return {
            "total_people": people[0][0] if people else 0,
            "total_companies": companies[0][0] if companies else 0,
            "total_skills": skills[0][0] if skills else 0,
            "total_projects": projects[0][0] if projects else 0,
            "total_connections": connections[0][0] if connections else 0,
        }
    except DatabaseConnectionError:
        return _get_demo_payload()["dashboard"]
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Unable to load dashboard statistics") from exc


@app.get("/people")
def get_people():
    """Return all people in the graph."""
    try:
        with get_session() as session:
            records = list(session.run(GET_ALL_PEOPLE_QUERY))
        return [
            {
                "id": record["id"],
                "name": record["name"],
                "email": record["email"],
                "location": record["location"],
            }
            for record in records
        ]
    except DatabaseConnectionError:
        return _get_demo_payload()["people"]
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Unable to load people") from exc


@app.get("/person/{name}")
def get_person_profile(name: str):
    """Return a detailed profile for a person."""
    if not name or not name.strip():
        raise HTTPException(status_code=400, detail="Person name is required")

    try:
        with get_session() as session:
            record = session.run(GET_PERSON_PROFILE_QUERY, {"name": name.strip()}).single()

        if record is None:
            raise UserNotFoundError(f"Person '{name}' was not found")

        return {
            "profile": {
                "name": record["name"],
                "email": record["email"],
                "location": record["location"],
            },
            "company": {
                "name": record["company_name"],
                "industry": record["company_industry"],
            },
            "skills": [skill for skill in record["skills"] if skill],
            "projects": [project for project in record["projects"] if project],
            "direct_connections": [
                connection for connection in record["direct_connections"] if connection
            ],
        }
    except DatabaseConnectionError:
        profile = _get_demo_payload()["profiles"].get(name.strip())
        if profile is None:
            raise HTTPException(status_code=404, detail=f"Person '{name}' was not found") from None
        return profile
    except UserNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Unable to load person profile") from exc


@app.get("/referrals/{name}")
def get_referrals(name: str):
    """Find people reachable within one to three KNOWS hops."""
    if not name or not name.strip():
        raise HTTPException(status_code=400, detail="Person name is required")

    try:
        with get_session() as session:
            records = list(session.run(GET_REFERRALS_QUERY, {"name": name.strip()}))

        return [
            {"contact_name": record["contact_name"], "company_name": record["company_name"]}
            for record in records
        ]
    except DatabaseConnectionError:
        return _get_demo_payload()["referrals"].get(name.strip(), [])
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Unable to find referrals") from exc


@app.get("/shortest-path")
def get_shortest_path(
    start_person: Optional[str] = Query(default=None, alias="start_person"),
    end_person: Optional[str] = Query(default=None, alias="end_person"),
):
    """Return the shortest KNOWS path between two people."""
    if not start_person or not end_person:
        raise HTTPException(status_code=400, detail="Both start_person and end_person are required")

    try:
        with get_session() as session:
            record = session.run(
                GET_SHORTEST_PATH_QUERY,
                {"start_person": start_person.strip(), "end_person": end_person.strip()},
            ).single()

        if record is None:
            raise ValidationError("No path was found between the selected people")

        return {"path": record["path"]}
    except DatabaseConnectionError:
        path = _get_demo_payload()["paths"].get(start_person.strip(), {}).get(end_person.strip())
        if path is None:
            raise HTTPException(status_code=404, detail="No path was found between the selected people") from None
        return {"path": path}
    except ValidationError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Unable to calculate network path") from exc


@app.get("/recommended-connections/{name}")
def get_recommended_connections(name: str):
    """Recommend new connections based on mutual relationships and shared skills."""
    if not name or not name.strip():
        raise HTTPException(status_code=400, detail="Person name is required")

    try:
        with get_session() as session:
            records = list(session.run(GET_RECOMMENDED_CONNECTIONS_QUERY, {"name": name.strip()}))

        return [
            {
                "name": record["name"],
                "location": record["location"],
                "mutual_connection": record["mutual_connection"],
                "shared_skills": record["shared_skills"],
                "shared_projects": record["shared_projects"],
                "reason": (
                    "Mutual connection and shared background"
                    if record["shared_skills"] or record["shared_projects"]
                    else "Strong mutual connection"
                ),
            }
            for record in records
        ]
    except DatabaseConnectionError:
        return _get_demo_payload()["recommendations"].get(name.strip(), [])
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Unable to recommend connections") from exc


@app.get("/")
def health_check():
    return {"status": "ok", "service": "CareerConnect Graph API"}


@app.get("/health/db")
def database_health_check():
    """Verify that the backend can reach the configured graph database."""
    try:
        with get_session() as _:
            return {"status": "ok", "database": "connected"}
    except DatabaseConnectionError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
