from fastapi import FastAPI, APIRouter
from databases import Database
from sqlalchemy import create_engine, Table, Column, Integer, String, Boolean, DateTime
import sqlalchemy
from pydantic import BaseModel, validator
from typing import Optional

app = FastAPI()

create_task_router = APIRouter()
read_task_router = APIRouter()
update_task_router = APIRouter()
delete_task_router = APIRouter()

# Setting up the root

@app.get("/")
async def read_root():
    return {"message" : "API started, root GET function enabled"}





# Setting up database

DATABASE_URL = "sqlite:///./test.db"
database = Database(DATABASE_URL)
metadata = sqlalchemy.MetaData()

engine = create_engine(DATABASE_URL, echo=True)

@app.on_event("startup")
async def startup():
    # Create tables if they don't exist
    metadata.create_all(engine)
    await database.connect()

tasks = Table(
    "tasks",
    metadata,
    Column("id", String, primary_key = True),
    Column("title", String(length=100)),
    Column("description", String(length=100)),
    Column("is_completed", Boolean, default = False)

)

# CRUD Operations - Definitions

#post
class TaskCreate(BaseModel):
    id : str
    title : str
    description : Optional[str] = None
    is_completed: Optional[bool] = False

    class Configure:
        example_schema = {
            "example" : {
                "id" : "1sfwsf0483",
                "title" : "sample_title",
                "description" : "sample description of a task", 
                "is_completed" : False
            }
        }
    
    @validator("id")
    def check_id(cls, value):
        if value is None or not isinstance(value, str):
            raise ValueError("id must be a string")
        return value  # Return value if it's valid
    
    @validator("title")
    def check_title(cls, value):
        if value is None or not isinstance(value, str):
            raise ValueError("The title must be a string")
        return value 
    

#get
class TaskRead(BaseModel) : 
    id : str
    title : Optional[str] = None

#put
class TaskUpdate(BaseModel):
    id : str
    title : Optional[str] = None
    description : Optional[str] = None
    is_completed : Optional[bool] = False

#delete
class TaskDelete(BaseModel):
    id : str
    title : Optional[str] = None


async def create_task(create_task_schema : TaskCreate):
    query = tasks.insert().values(
        id = create_task_schema.id, title = create_task_schema.title, description = create_task_schema.description, is_completed = create_task_schema.is_completed
    )
    await database.execute(query)

@create_task_router.post("/tasks/")
async def create_task_route(create_task_schema : TaskCreate):
    
    return await create_task(create_task_schema)

async def read_task(read_task_schema : TaskRead) : 
    if read_task_schema.title:
        query = tasks.select().where(tasks.c.id == read_task_schema.id and tasks.c.title == read_task_schema.title)
    else:
        query = tasks.select().where(tasks.c.id == read_task_schema.id)
    
    result = await database.execute(query)
    if result is None:
        print("Got nothing")
        raise Exception
    else:
        return {"data" : result}

@read_task_router.get("/tasks/{read_task_schema.id}/")
async def read_task_route(read_task_schema):
    return await read_task(read_task_schema)

async def update_task(update_task_schema : TaskUpdate) : 
    if update_task_schema.title:
        try:
            query = tasks.update().where(tasks.c.id == update_task_schema.id).values(
                tasks.c.title == update_task_schema.title, 
                tasks.c.description == update_task_schema.description,
                tasks.c.is_completed == update_task_schema.is_completed
            )
        except Exception as e:
            print(f"There was an error: {str(e)} ")
        
        result = await database.execute(query)
        if result.rowcount == 0:
            return {"message" : "No task updated"}
        else:
            return {"message" : "Task updated successfully"}

@update_task_router.get("/tasks/{update_task_schema.id}/")
async def update_task_route(update_task_schema):
    return await update_task_route(update_task_schema)

async def delete_task(delete_task_schema : TaskDelete) : 
    try:
        query = tasks.delete().where(tasks.c.id == delete_task_schema.id)
    except Exception as e:
        print(f"There was an error: {str(e)} ")
    
    result = await database.execute(query)
    
    if result.rowcount == 0:  
        return {"message" : "No task deleted"}
    else:
        return {"message" : "Task deleted successfully"}

@delete_task_router.get("/tasks/{delete_task_schema.id}/")
async def delete_task_route(delete_task_schema):
    return await delete_task(delete_task_schema)


app.include_router(create_task_router, prefix = "/CREATE")
app.include_router(read_task_router, prefix = "/READ")
app.include_router(update_task_router, prefix = "/UPDATE")
app.include_router(delete_task_router, prefix = "/DELETE")