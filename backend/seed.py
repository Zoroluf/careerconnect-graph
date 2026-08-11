import os

from dotenv import load_dotenv

from db import get_session

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

PEOPLE = [
    {"id": "person-1", "name": "Ava Patel", "email": "ava.patel@northstar.dev", "location": "Seattle", "company_id": "company-1", "skill_ids": ["skill-1", "skill-2", "skill-3"]},
    {"id": "person-2", "name": "Liam Chen", "email": "liam.chen@northstar.dev", "location": "Austin", "company_id": "company-2", "skill_ids": ["skill-4", "skill-5", "skill-6"]},
    {"id": "person-3", "name": "Maya Rodriguez", "email": "maya.rodriguez@vertex.ai", "location": "Chicago", "company_id": "company-3", "skill_ids": ["skill-7", "skill-8", "skill-9"]},
    {"id": "person-4", "name": "Noah Brooks", "email": "noah.brooks@vertex.ai", "location": "Denver", "company_id": "company-4", "skill_ids": ["skill-10", "skill-11", "skill-12"]},
    {"id": "person-5", "name": "Sofia Kim", "email": "sofia.kim@synergylabs.io", "location": "San Francisco", "company_id": "company-5", "skill_ids": ["skill-13", "skill-14", "skill-15"]},
    {"id": "person-6", "name": "Ethan Martinez", "email": "ethan.martinez@synergylabs.io", "location": "Miami", "company_id": "company-6", "skill_ids": ["skill-16", "skill-17", "skill-18"]},
    {"id": "person-7", "name": "Olivia Johnson", "email": "olivia.johnson@quantix.com", "location": "Boston", "company_id": "company-7", "skill_ids": ["skill-1", "skill-19", "skill-20"]},
    {"id": "person-8", "name": "James Lee", "email": "james.lee@quantix.com", "location": "Atlanta", "company_id": "company-8", "skill_ids": ["skill-2", "skill-4", "skill-7"]},
    {"id": "person-9", "name": "Zara Khan", "email": "zara.khan@northwind.org", "location": "New York", "company_id": "company-9", "skill_ids": ["skill-5", "skill-8", "skill-11"]},
    {"id": "person-10", "name": "Daniel Ortiz", "email": "daniel.ortiz@northwind.org", "location": "Los Angeles", "company_id": "company-10", "skill_ids": ["skill-6", "skill-9", "skill-12"]},
    {"id": "person-11", "name": "Grace Thompson", "email": "grace.thompson@northstar.dev", "location": "Seattle", "company_id": "company-1", "skill_ids": ["skill-3", "skill-10", "skill-13"]},
    {"id": "person-12", "name": "Benjamin Cruz", "email": "benjamin.cruz@vertex.ai", "location": "Austin", "company_id": "company-2", "skill_ids": ["skill-14", "skill-15", "skill-16"]},
    {"id": "person-13", "name": "Priya Nair", "email": "priya.nair@vertex.ai", "location": "Chicago", "company_id": "company-3", "skill_ids": ["skill-17", "skill-18", "skill-19"]},
    {"id": "person-14", "name": "Caleb Hughes", "email": "caleb.hughes@synergylabs.io", "location": "Denver", "company_id": "company-4", "skill_ids": ["skill-20", "skill-1", "skill-4"]},
    {"id": "person-15", "name": "Nina Alvarez", "email": "nina.alvarez@synergylabs.io", "location": "San Diego", "company_id": "company-5", "skill_ids": ["skill-2", "skill-5", "skill-8"]},
    {"id": "person-16", "name": "Mateo Flores", "email": "mateo.flores@quantix.com", "location": "Phoenix", "company_id": "company-6", "skill_ids": ["skill-6", "skill-10", "skill-14"]},
    {"id": "person-17", "name": "Hannah Brooks", "email": "hannah.brooks@quantix.com", "location": "Portland", "company_id": "company-7", "skill_ids": ["skill-7", "skill-11", "skill-15"]},
    {"id": "person-18", "name": "Owen Fisher", "email": "owen.fisher@northwind.org", "location": "Houston", "company_id": "company-8", "skill_ids": ["skill-9", "skill-12", "skill-16"]},
    {"id": "person-19", "name": "Mila Santos", "email": "mila.santos@northwind.org", "location": "Philadelphia", "company_id": "company-9", "skill_ids": ["skill-13", "skill-17", "skill-20"]},
    {"id": "person-20", "name": "Leo Cooper", "email": "leo.cooper@northstar.dev", "location": "Dallas", "company_id": "company-10", "skill_ids": ["skill-3", "skill-6", "skill-18"]},
    {"id": "person-21", "name": "Amelia Ross", "email": "amelia.ross@northstar.dev", "location": "Chicago", "company_id": "company-1", "skill_ids": ["skill-4", "skill-7", "skill-10"]},
    {"id": "person-22", "name": "Isaac Walker", "email": "isaac.walker@vertex.ai", "location": "Toronto", "company_id": "company-2", "skill_ids": ["skill-5", "skill-8", "skill-11"]},
    {"id": "person-23", "name": "Harper White", "email": "harper.white@vertex.ai", "location": "Vancouver", "company_id": "company-3", "skill_ids": ["skill-12", "skill-13", "skill-14"]},
    {"id": "person-24", "name": "Lucas Green", "email": "lucas.green@synergylabs.io", "location": "Austin", "company_id": "company-4", "skill_ids": ["skill-15", "skill-16", "skill-17"]},
    {"id": "person-25", "name": "Aiden Scott", "email": "aiden.scott@synergylabs.io", "location": "Denver", "company_id": "company-5", "skill_ids": ["skill-18", "skill-19", "skill-20"]},
    {"id": "person-26", "name": "Ella Bennett", "email": "ella.bennett@quantix.com", "location": "Seattle", "company_id": "company-6", "skill_ids": ["skill-1", "skill-3", "skill-5"]},
    {"id": "person-27", "name": "Henry Reed", "email": "henry.reed@quantix.com", "location": "Phoenix", "company_id": "company-7", "skill_ids": ["skill-2", "skill-6", "skill-9"]},
    {"id": "person-28", "name": "Scarlett Diaz", "email": "scarlett.diaz@northwind.org", "location": "Houston", "company_id": "company-8", "skill_ids": ["skill-4", "skill-10", "skill-13"]},
    {"id": "person-29", "name": "Jack Simmons", "email": "jack.simmons@northwind.org", "location": "Miami", "company_id": "company-9", "skill_ids": ["skill-7", "skill-11", "skill-15"]},
    {"id": "person-30", "name": "Lily Foster", "email": "lily.foster@northstar.dev", "location": "San Jose", "company_id": "company-10", "skill_ids": ["skill-8", "skill-12", "skill-16"]},
]

COMPANIES = [
    {"id": "company-1", "name": "Northstar Labs", "industry": "AI Research"},
    {"id": "company-2", "name": "Vertex Dynamics", "industry": "Cloud Infrastructure"},
    {"id": "company-3", "name": "Summit Analytics", "industry": "Data Platforms"},
    {"id": "company-4", "name": "Synergy Labs", "industry": "Cybersecurity"},
    {"id": "company-5", "name": "Crestline AI", "industry": "Machine Learning"},
    {"id": "company-6", "name": "Quantix Systems", "industry": "Fintech"},
    {"id": "company-7", "name": "Apex Digital", "industry": "Product Engineering"},
    {"id": "company-8", "name": "Northwind Ventures", "industry": "Venture Capital"},
    {"id": "company-9", "name": "Brightlane Health", "industry": "Health Tech"},
    {"id": "company-10", "name": "Atlas Network", "industry": "Enterprise Software"},
]

SKILLS = [
    {"id": "skill-1", "name": "Python"},
    {"id": "skill-2", "name": "FastAPI"},
    {"id": "skill-3", "name": "Graph Databases"},
    {"id": "skill-4", "name": "React"},
    {"id": "skill-5", "name": "TypeScript"},
    {"id": "skill-6", "name": "System Design"},
    {"id": "skill-7", "name": "Data Modeling"},
    {"id": "skill-8", "name": "Cloud Architecture"},
    {"id": "skill-9", "name": "DevOps"},
    {"id": "skill-10", "name": "Cybersecurity"},
    {"id": "skill-11", "name": "Product Strategy"},
    {"id": "skill-12", "name": "Leadership"},
    {"id": "skill-13", "name": "Machine Learning"},
    {"id": "skill-14", "name": "Natural Language Processing"},
    {"id": "skill-15", "name": "UX Research"},
    {"id": "skill-16", "name": "Go"},
    {"id": "skill-17", "name": "Docker"},
    {"id": "skill-18", "name": "Kubernetes"},
    {"id": "skill-19", "name": "SQL"},
    {"id": "skill-20", "name": "ETL Pipelines"},
]

PROJECTS = [
    {"id": "project-1", "name": "Skill Graph Explorer", "description": "A graph-based experience for discovering adjacent skills across teams.", "skill_ids": ["skill-1", "skill-3", "skill-4"]},
    {"id": "project-2", "name": "Referral Intelligence", "description": "A tool for recommending internal experts using network traversal.", "skill_ids": ["skill-2", "skill-3", "skill-5"]},
    {"id": "project-3", "name": "Cloud Migration", "description": "An initiative to modernize legacy infrastructure using containerization.", "skill_ids": ["skill-8", "skill-17", "skill-18"]},
    {"id": "project-4", "name": "Threat Monitoring", "description": "A security platform that identifies suspicious login patterns in real time.", "skill_ids": ["skill-10", "skill-9", "skill-6"]},
    {"id": "project-5", "name": "Clinical Insights", "description": "A healthcare analytics dashboard for monitoring patient outcomes.", "skill_ids": ["skill-13", "skill-20", "skill-19"]},
    {"id": "project-6", "name": "Customer Journey Lab", "description": "A product analytics experience for mapping customer behavior over time.", "skill_ids": ["skill-11", "skill-15", "skill-4"]},
    {"id": "project-7", "name": "Knowledge Network", "description": "A knowledge base that links experts and projects in a graph.", "skill_ids": ["skill-3", "skill-7", "skill-14"]},
    {"id": "project-8", "name": "Identity Platform", "description": "A secure identity and access stack for multi-tenant environments.", "skill_ids": ["skill-10", "skill-16", "skill-17"]},
    {"id": "project-9", "name": "Data Fabric", "description": "A unified pipeline for connecting transactional and analytical data sources.", "skill_ids": ["skill-7", "skill-19", "skill-20"]},
    {"id": "project-10", "name": "AI Assistant Studio", "description": "A collaborative workspace for designing prompt-based copilots.", "skill_ids": ["skill-1", "skill-13", "skill-14"]},
]

KNOWS_CONNECTIONS = {
    "person-1": ["person-2", "person-3", "person-4"],
    "person-2": ["person-5", "person-6", "person-7"],
    "person-3": ["person-8", "person-9"],
    "person-4": ["person-10", "person-11"],
    "person-5": ["person-12", "person-13"],
    "person-6": ["person-14", "person-15"],
    "person-7": ["person-16", "person-17"],
    "person-8": ["person-18", "person-19"],
    "person-9": ["person-20", "person-21"],
    "person-10": ["person-22", "person-23"],
    "person-11": ["person-24", "person-25"],
    "person-12": ["person-26", "person-27"],
    "person-13": ["person-28", "person-29"],
    "person-14": ["person-30", "person-1"],
    "person-15": ["person-2", "person-3"],
    "person-16": ["person-4", "person-5"],
    "person-17": ["person-6", "person-7"],
    "person-18": ["person-8", "person-9"],
    "person-19": ["person-10", "person-11"],
    "person-20": ["person-12", "person-13"],
    "person-21": ["person-14", "person-15"],
    "person-22": ["person-16", "person-17"],
    "person-23": ["person-18", "person-19"],
    "person-24": ["person-20", "person-21"],
    "person-25": ["person-22", "person-23"],
    "person-26": ["person-24", "person-25"],
    "person-27": ["person-26", "person-27"],
    "person-28": ["person-28", "person-29"],
    "person-29": ["person-30", "person-1"],
    "person-30": ["person-2", "person-4"],
}


def seed_database() -> None:
    with get_session() as session:
        session.run("MATCH (n) DETACH DELETE n")

        for company in COMPANIES:
            session.run(
                """
                MERGE (c:Company {id: $id})
                SET c.name = $name, c.industry = $industry
                """,
                {"id": company["id"], "name": company["name"], "industry": company["industry"]},
            )

        for skill in SKILLS:
            session.run(
                """
                MERGE (s:Skill {id: $id})
                SET s.name = $name
                """,
                {"id": skill["id"], "name": skill["name"]},
            )

        for project in PROJECTS:
            session.run(
                """
                MERGE (p:Project {id: $id})
                SET p.name = $name, p.description = $description
                """,
                {
                    "id": project["id"],
                    "name": project["name"],
                    "description": project["description"],
                },
            )

        for person in PEOPLE:
            session.run(
                """
                MERGE (p:Person {id: $id})
                SET p.name = $name, p.email = $email, p.location = $location
                """,
                {
                    "id": person["id"],
                    "name": person["name"],
                    "email": person["email"],
                    "location": person["location"],
                },
            )

        for person in PEOPLE:
            session.run(
                """
                MATCH (p:Person {id: $person_id}), (c:Company {id: $company_id})
                MERGE (p)-[:WORKS_AT]->(c)
                """,
                {"person_id": person["id"], "company_id": person["company_id"]},
            )

            for skill_id in person["skill_ids"]:
                session.run(
                    """
                    MATCH (p:Person {id: $person_id}), (s:Skill {id: $skill_id})
                    MERGE (p)-[:HAS_SKILL]->(s)
                    """,
                    {"person_id": person["id"], "skill_id": skill_id},
                )

        for project in PROJECTS:
            for skill_id in project["skill_ids"]:
                session.run(
                    """
                    MATCH (p:Project {id: $project_id}), (s:Skill {id: $skill_id})
                    MERGE (p)-[:USES]->(s)
                    """,
                    {"project_id": project["id"], "skill_id": skill_id},
                )

            for person in PEOPLE:
                if project["id"] in ["project-1", "project-2", "project-3", "project-4", "project-5", "project-6", "project-7", "project-8", "project-9", "project-10"]:
                    pass

        for person in PEOPLE:
            for target_id in KNOWS_CONNECTIONS.get(person["id"], []):
                session.run(
                    """
                    MATCH (a:Person {id: $source_id}), (b:Person {id: $target_id})
                    MERGE (a)-[:KNOWS]->(b)
                    """,
                    {"source_id": person["id"], "target_id": target_id},
                )

        for person in PEOPLE:
            for project in PROJECTS:
                if person["name"].split()[0] in {"Ava", "Liam", "Maya", "Noah", "Sofia"}:
                    session.run(
                        """
                        MATCH (p:Person {id: $person_id}), (pr:Project {id: $project_id})
                        MERGE (p)-[:WORKED_ON]->(pr)
                        """,
                        {"person_id": person["id"], "project_id": project["id"]},
                    )


def main() -> None:
    seed_database()
    print("Seed data created successfully")


if __name__ == "__main__":
    main()
