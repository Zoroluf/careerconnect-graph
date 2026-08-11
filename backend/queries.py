DASHBOARD_PEOPLE_QUERY = "MATCH (p:Person) RETURN count(p) AS total"
DASHBOARD_COMPANIES_QUERY = "MATCH (c:Company) RETURN count(c) AS total"
DASHBOARD_SKILLS_QUERY = "MATCH (s:Skill) RETURN count(s) AS total"
DASHBOARD_PROJECTS_QUERY = "MATCH (p:Project) RETURN count(p) AS total"
DASHBOARD_CONNECTIONS_QUERY = "MATCH ()-[r:KNOWS]->() RETURN count(r) AS total"

GET_ALL_PEOPLE_QUERY = """
MATCH (p:Person)
RETURN p.id AS id, p.name AS name, p.email AS email, p.location AS location
ORDER BY p.name
"""

GET_PERSON_PROFILE_QUERY = """
MATCH (p:Person {name: $name})
OPTIONAL MATCH (p)-[:WORKS_AT]->(company:Company)
OPTIONAL MATCH (p)-[:HAS_SKILL]->(skill:Skill)
OPTIONAL MATCH (p)-[:WORKED_ON]->(project:Project)
OPTIONAL MATCH (p)-[:KNOWS]->(connection:Person)
RETURN
  p.name AS name,
  p.email AS email,
  p.location AS location,
  company.name AS company_name,
  company.industry AS company_industry,
  collect(DISTINCT skill.name) AS skills,
  collect(DISTINCT project.name) AS projects,
  collect(DISTINCT connection.name) AS direct_connections
"""

GET_REFERRALS_QUERY = """
MATCH (p:Person {name: $name})-[:KNOWS*1..3]->(contact:Person)-[:WORKS_AT]->(company:Company)
RETURN DISTINCT contact.name AS contact_name, company.name AS company_name
ORDER BY contact_name
"""

GET_SHORTEST_PATH_QUERY = """
MATCH (start:Person {name: $start_person}), (end:Person {name: $end_person})
MATCH path = shortestPath((start)-[:KNOWS*..20]-(end))
RETURN [node IN nodes(path) | node.name] AS path
"""

GET_RECOMMENDED_CONNECTIONS_QUERY = """
MATCH (person:Person {name: $name})-[:KNOWS]->(friend:Person)-[:KNOWS]->(candidate:Person)
WHERE candidate <> person AND NOT (person)-[:KNOWS]->(candidate)
OPTIONAL MATCH (person)-[:HAS_SKILL]->(personSkill:Skill)
OPTIONAL MATCH (candidate)-[:HAS_SKILL]->(candidateSkill:Skill)
OPTIONAL MATCH (person)-[:WORKED_ON]->(personProject:Project)
OPTIONAL MATCH (candidate)-[:WORKED_ON]->(candidateProject:Project)
WITH candidate, friend,
     collect(DISTINCT personSkill.name) AS personSkills,
     collect(DISTINCT candidateSkill.name) AS candidateSkills,
     collect(DISTINCT personProject.name) AS personProjects,
     collect(DISTINCT candidateProject.name) AS candidateProjects
RETURN DISTINCT
  candidate.name AS name,
  candidate.location AS location,
  friend.name AS mutual_connection,
  [skill IN candidateSkills WHERE skill IN personSkills] AS shared_skills,
  [project IN candidateProjects WHERE project IN personProjects] AS shared_projects
ORDER BY size(shared_skills) DESC, size(shared_projects) DESC
"""
