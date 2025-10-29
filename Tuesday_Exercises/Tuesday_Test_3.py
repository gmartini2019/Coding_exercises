import pandas as pd
import json
from fastapi import FastAPI, APIRouter, HTTPException
from pydantic import BaseModel, validator
from typing import Optional
from neo4j import AsyncGraphDatabase

NEO4J_URL = "bolt://localhost:7687"
NEO4J_USER = "neo4j"
NEO4J_PASSWORD = "NEO4J PASSWORD"
driver = AsyncGraphDatabase.driver(NEO4J_URL, auth=(NEO4J_USER, NEO4J_PASSWORD))

app = FastAPI()

athlete_router = APIRouter()
team_router = APIRouter()
relationship_router = APIRouter()

class Athlete(BaseModel):
    id: str
    name : str
    specialization : str
    age: int
    personal_best_time : float

class Team(BaseModel):
    id : str
    team_name : str
    city : str
    rank : int


class Relationship(BaseModel):
    from_id : str
    to_id : str
    type_rel : str

relationship_type = ["COMPETED_IN", "IS_PART_OF"]

async def execute_query(query : str, parameters : dict = None):
    async with driver.session() as session:
        return await session.run(query, parameters)

@athlete_router.post("/athlete/")
async def create_athlete(athlete : Athlete):
    query = f'''
    CREATE (a : Athlete {{id : "{athlete.id}", name : "{athlete.name}", age : "{athlete.age}", specialization : "{athlete.specialization}", personal_best_time : "{athlete.personal_best_time}"}})
    RETURN a
    '''
    await execute_query(query, athlete.dict())
    return {"message" : "Athlete created successfully"}

@team_router.post("/team/")
async def create_team(team : Team):
    query = f'''
    CREATE (t : Team {{id : "{team.id}", team_name : "{team.team_name}", city : "{team.city}", rank : "{team.rank}"}})
    RETURN t
    '''
    await execute_query(query, team.dict())
    return {"message" : "Team created successfully"}

@relationship_router.post("/relationship/")
async def create_relationship(relationship : Relationship):
    query = f"""
    MATCH (a {{id: "{relationship.from_id}"}}), (b {{id: "{relationship.to_id}"}})
    CREATE (a)-[:{relationship.type_rel}]->(b)
    RETURN a, b
    """
    await execute_query(query, {"from_id": relationship.from_id, "to_id": relationship.to_id})
    return {"message": f"Relationship '{relationship.type_rel}' created between {relationship.from_id} and {relationship.to_id}"}


@app.get("/recommendations/team/{team_id}")
async def recommend_athletes_for_team(team_id : str):
    query = f"""
    MATCH (t:Team {{id: {team_id}}})<-[:BELONGS_TO]-(a:Athlete)
    RETURN a
    """
    result = await execute_query(query, {"team_id" : team_id})
    athletes = []
    async for record in result:
        athletes.append(record["a"]["name"])
    return {"recommendations": athletes}

@app.on_event("startup")
async def startup_event():
    try:
        async with driver.session() as session:
            await session.run("RETURN 1")
        print("Connected to Neo4j successfully!")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Could not connect to Neo4j: {str(e)}")

@app.on_event("shutdown")
async def shutdown_event():
    await driver.close()

app.include_router(athlete_router)
app.include_router(team_router)
app.include_router(relationship_router)