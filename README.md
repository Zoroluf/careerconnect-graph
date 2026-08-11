# CareerConnect Graph

CareerConnect Graph is a full-stack professional networking platform built around a graph database. It demonstrates relationship traversal, referral discovery, shortest path analysis, and intelligent connections using a graph-native data model.

## 1. Project Overview

This application combines:
- A FastAPI backend that exposes graph-based APIs
- A React + Vite frontend with Tailwind styling
- A CognoDB-compatible graph database powered by Neo4j-style Cypher queries

## 2. Why Graph Database

Graph databases are ideal for modeling professional networks because relationships are first-class citizens. In this project, they enable:
- fast traversal of professional connections
- referral discovery across multiple hops
- shortest path analysis between people
- recommendations based on shared skills, projects, and mutual contacts

## 3. Architecture Diagram

```text
React + Vite Frontend
  -> FastAPI REST API
  -> CognoDB / Neo4j-compatible Graph DB
```

## 4. Data Model Diagram

```text
(Person)-[:KNOWS]->(Person)
(Person)-[:WORKS_AT]->(Company)
(Person)-[:HAS_SKILL]->(Skill)
(Person)-[:WORKED_ON]->(Project)
(Project)-[:USES]->(Skill)
```

## 5. CognoDB Setup Instructions

1. Install and launch CognoDB or a Neo4j-compatible graph database.
2. Create a database and note the Bolt URI.
3. Set the credentials in your environment file.

Example:
```env
COGNODB_URI=bolt://localhost:7687
COGNODB_USER=neo4j
COGNODB_PASSWORD=your_password
```

## 6. Environment Setup

Backend:
```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

Frontend:
```bash
cd frontend
npm install
```

## 7. Seed Data Instructions

Run the seed script to populate the database:
```bash
cd backend
python seed.py
```

The seed process creates:
- 30 people
- 10 companies
- 20 skills
- 10 projects
- connected relationships using MERGE to avoid duplication

## 8. Running Backend

```bash
cd backend
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

## 9. Running Frontend

```bash
cd frontend
npm run dev
```

The UI will be available at http://localhost:5173.

## 10. API Documentation

The backend exposes these endpoints:
- GET /dashboard
- GET /people
- GET /person/{name}
- GET /referrals/{name}
- GET /shortest-path
- GET /recommended-connections/{name}

## 11. Main Cypher Queries

This project uses parameterized Cypher queries for:
- simple node lookups
- relationship traversal
- multi-hop referral discovery
- shortest path calculations
- recommendation ranking

## 12. Deployment Instructions

### Backend (Render)
1. Create a new Render Web Service
2. Connect this repository
3. Set the build command to install Python dependencies
4. Set the start command to:
```bash
uvicorn app:app --host 0.0.0.0 --port 10000
```

### Frontend (Vercel)
1. Create a Vercel project
2. Set the project root to the frontend folder
3. Configure the API URL as an environment variable:
```env
VITE_API_URL=https://your-backend-url.com
```

## 13. Screenshots Section

Add screenshots of the dashboard, people explorer, and network views once the app is running locally.
