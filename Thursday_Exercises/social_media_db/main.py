import sqlite3
from fastapi import FastAPI, APIRouter
from contextlib import asynccontextmanager


from sql_queries.lifespan_queries import CREATE_USERS_QUERY, CREATE_FRIENDS_QUERY, POPULATE_USERS_LIST, POPULATE_FRIENDS_LIST
from lifespan_on_startup import initiate_services_db, initiate_neo4j_graph
from class_configs.input_classes import SQL_create_user, SQL_create_friend, SQL_read_user, SQL_read_friend
from sql_CRUD.create import CREATE_user, CREATE_friend
from sql_CRUD.read import READ_user, READ_friend
from neo4j_utils.migrate_user_base import migrate_database
from neo4j_utils.model_user_relationships import model_user_relationships

app = FastAPI()

create_router = APIRouter()
read_router = APIRouter()
neo4j_router = APIRouter()



conn = None
graph = None

@app.on_event("startup")
async def initialize_services():
    
    global conn
    global graph

    conn = initiate_services_db(conn)
    

    graph = initiate_neo4j_graph(graph)
    


@create_router.post("/create_user")
async def create_user_router(scr : SQL_create_user):
    global conn
    print(type(conn))
    message = await CREATE_user(conn, scr)
    return message

@create_router.post("/create_friend")
async def create_friend_router(scf : SQL_create_friend):
    global conn
    message = await CREATE_friend(conn, scf)
    return message

@read_router.get("/get_user")
async def read_user_router(user_id = None, email = None, username = None, created_at = None):
    global conn
    
    sru =  SQL_read_user()
    sru.user_id = user_id
    sru.email = email
    sru.username = username
    sru.created_at = created_at
    
    message = await READ_user(conn, sru)
    print(message)
    return message

@read_router.get("/get_friends")
async def read_friends_router(user_id):
    srf =  SQL_read_friend()
    srf.user_id = user_id
    global conn
    message = await READ_friend(conn, srf)
    print(message)
    return message

@neo4j_router.put("/migrate_database")
def migrate_database_router():

    global conn
    global graph
    print(type(graph))
    message =  migrate_database(conn, graph)
    return message

@neo4j_router.put("/model_relationships")
def model_user_relationships_router():
    global conn
    global graph

    message = model_user_relationships(conn, graph)

    return message

app.include_router(create_router)
app.include_router(read_router)
app.include_router(neo4j_router)

@app.on_event("shutdown")
async def shutdown():
    if conn:
        conn.close()
    print("And we're done")