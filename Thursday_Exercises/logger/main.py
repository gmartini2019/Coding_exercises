from fastapi import FastAPI, APIRouter
import pandas as pd
import sqlite3
from typing import Optional
from pydantic import BaseModel, validator
import datetime
from datetime import timedelta
from contextlib import asynccontextmanager

from class_configs.classes import Log, CREATE_log_input

conn = None

app = FastAPI()
create_log_endpoint = APIRouter()
search_log_endpoint = APIRouter()
archive_log_endpoint = APIRouter()

cutoff_days = 2

@asynccontextmanager
async def lifespan(app: FastAPI):
    global conn
    try:
        conn = sqlite3.connect(":memory:")
        cursor = conn.cursor()

        create_table_sql_query = """
        CREATE TABLE logs(
            id INTEGER primary key,
            user_id VARCHAR(100),
            creation_date DATE,
            level VARCHAR(100)
        );"""
        cursor.execute(create_table_sql_query)
        conn.commit()

        print("Connection to database opened")
        yield  
    finally:
        if conn:
            conn.close()
        print("Connection to database closed")
app = FastAPI(lifespan=lifespan)
async def create_log(cli : CREATE_log_input):
    global conn
    try:

        cursor = conn.cursor()

    except Exception as e:

        print(f"Error when trying to connect to connection: {str(e)}")
        raise Exception
    
    insert_query = """
    INSERT INTO logs (id, user_id, creation_date, level)
    VALUES (?, ?, ?, ?);
    """
    try:

        cursor.execute(insert_query, (cli.id, cli.user_id, cli.creation_date.strftime('%Y-%m-%d'), cli.level))

        conn.commit()

    except Exception as e:

        print(f"Error when trying to execute query: {str(e)}")
        raise Exception
    
    conn.commit()

    return {"message": f"Log with id {cli.id} created successfully."}

@create_log_endpoint.post("/create")
async def create_log_router(cli : CREATE_log_input):
    message = await create_log(cli)
    return message

async def search_log(
    id : Optional[int] = None,
    user_id : Optional[str] = None,
    creation_date : datetime.datetime = None,
    level : Optional[str] = None,
):
    global conn
    cursor = conn.cursor()

    conditions  = []

    if id is None and user_id is None and creation_date is None and level is None:
        print("Add at least one value")
        raise Exception
    
    base_select_query = "SELECT * FROM logs WHERE "
    if id:
        conditions.append(f"id = {id}")
    if user_id:
        conditions.append(f"user_id = '{user_id}'")
    if creation_date:
        conditions.append(f"creation_date = '{creation_date}'")
    if level:
        conditions.append(f"level = '{level}'")
    
    complete_filters = " AND ".join(conditions)
    full_query = base_select_query + complete_filters + ";"

    print(full_query)

    cursor.execute(full_query)
    results = cursor.fetchall()

    conn.commit()
    return {"data" : results}

@search_log_endpoint.get("/read")
async def create_search_log_router(
    id : Optional[int] = None,
    user_id : Optional[str] = None,
    creation_date : datetime.datetime = None,
    level : Optional[str] = None
    ):
    results = await search_log(id, user_id, creation_date, level)
    return results

@archive_log_endpoint.get("/archive")
async def archive_older_logs():
    global conn
    cursor = conn.cursor()
    cutoff_time = datetime.datetime.utcnow() - timedelta(days=cutoff_days)
    select_query = "SELECT * FROM logs WHERE creation_date < ?"
    await cursor.execute(select_query, (cutoff_time,))
    old_logs =  cursor.fetchall()
    old_logs = await cursor.fetchall()

    if not old_logs:
        print("No logs to archive.")
        return
    
    with open("archived_logs.txt", "w") as file:
            for log in old_logs:
            # Format log into a string before writing it to the file
                log_entry = f"Log ID: {log['log_id']}, Log Level: {log['log_level']}, Message: {log['message']}, Created At: {log['creation_date']}\n"
                file.write(log_entry)

    delete_query = f"DELETE from logs WHERE creation_date < {cutoff_time}"

    conn.commit()


app.include_router(create_log_endpoint)
app.include_router(search_log_endpoint)
app.include_router(archive_log_endpoint)