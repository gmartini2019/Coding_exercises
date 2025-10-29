from fastapi import FastAPI, APIRouter, HTTPException, Depends
import json
import time
from fastapi_jwt_auth import AuthJWT
from fastapi_jwt_auth.exceptions import AuthJWTException

from internet_search.internet_search import internet_search
from inverted_index_utils.inv_ind import update_inverted_index
from inverted_index_utils.inverted_index_search import inverted_index_search
from keyword_search.fuzzy_kw_search import fuzzy_keyword_search
from neo4j_utils.initialize_neo4j import initiate_neo4j_graph
from neo4j_utils.migrate_index_to_neo4j import migrate_index
from jwt_auth.handle_login import Settings, UserLogin, fake_users_db

app = FastAPI()
graph = None

inverted_index = {}
internet_results = None

@app.on_event("startup")
async def initialize_graph():
    global graph
    graph = initiate_neo4j_graph(graph, "neo4j", "Giulio02@")

@AuthJWT.load_config
async def get_config():
    return Settings()

@app.exception_handler(AuthJWTException)
async def awt_exception_handler(request, exc) : 
    return {
        "status_code" : 401,
        "content" : {"detail": exc.message}
    }




@app.post("/internet")
async def nlp_query(query : str):
    global internet_results
    internet_results = internet_search(query)
    return internet_results

@app.put("/inverted_index/update_index")
async def update_inverted_index_router():
    global internet_results
    global inverted_index
    inverted_index = update_inverted_index(inverted_index, internet_results)
    return {"data" : inverted_index}

@app.put("/inverted_index/perform_search")
async def fuzzy_search_inverted_index(nlp_query : str, threshold : float = 0.5):
    global inverted_index
    start_time = time.time()
    result = inverted_index_search(inverted_index, nlp_query, threshold)
    end_time = time.time()
    total_execution_time = end_time - start_time
    data = {
        "time" : total_execution_time,
        "result" : result
    }
    return {"data" : data}

@app.put("/inverted_index/keyword_search")
async def fuzzy_kw_inverted_index(nlp_query : str, threshold : float = 0.5):
    global inverted_index
    start_time = time.time()
    result = fuzzy_keyword_search(inverted_index, nlp_query, threshold)
    end_time = time.time()
    total_execution_time = end_time - start_time
    data = {
        "time" : total_execution_time,
        "result" : result
    }
    return {"data" : data}

@app.post("/login")
async def login(user : UserLogin, Authorize: AuthJWT = Depends()):
    db_user = fake_users_db.get(user.username, None)
    if db_user and db_user["password"] == user.password:
        access_token = Authorize.create_access_token(subject=user.username)
        return {"access_token": access_token}
    raise HTTPException(status_code=401, detail="Bad username or password")

@app.put("/neo4j")
async def add_data_in_neo4j():
    global inverted_index
    global graph
    migrate_index(graph, inverted_index)
    return {"message" : "Data added successfully"}

