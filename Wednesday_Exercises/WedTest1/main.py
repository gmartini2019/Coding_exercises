import pandas as pd
import json 
import chromadb 
from fastapi import FastAPI, APIRouter
from pydantic import BaseModel, validator
from typing import Optional
import chromadb
from sentence_transformers import SentenceTransformer

from chroma.chroma_db_load import load_chroma
from embedding_model.download_embedding_model import download_embedding_model
from utils.utils import find_max_id
from CRUD_classes.CRUD_classes import CREATE_book_input, READ_book_input, UPDATE_book_input, DELETE_book_input

app = FastAPI()
crud_router = APIRouter()
cosine_similarity_router = APIRouter()

book_index = None
client = None
embedding_model = None





@app.on_event("startup")
async def initialize_chroma_and_load():
    global client, book_index, embedding_model
    
    client, book_index = load_chroma()

    embedding_model = download_embedding_model()

#CRUD operations
def READ_book(
    author : str, title : str, country : str, language : str, year : int
):
    global book_index
    l = READ_book_input()
    l.author = author
    l.title = title
    l.country = country
    l.language = language
    l.year = year

    filters = {}

    filters = {}

    filters = {key: value for key, value in {
        "author": read_input.author,
        "country": read_input.country,
        "title": read_input.title,
        "language": read_input.language,
        "year": read_input.year,
    }.items() if value is not None}
    book_results = book_index.query(
        query_texts = [""],
        n_results = 100,
        where = filters
    )

    return book_results

@crud_router.get("/crud/read")
async def READ_book(
    author : str = None, title : str = None, country : str = None, language : str = None, year : int = None, id : int = None
):
    global book_index
    l = READ_book_input()
    l.author = author
    l.title = title
    l.country = country
    l.language = language
    l.year = year

    filters = {}

    filters = {key: value for key, value in {
        "author": l.author,
        "country": l.country,
        "title": l.title,
        "language": l.language,
        "year": l.year,
        "id" : l.id
    }.items() if value is not None}

    book_results = book_index.query(
        query_texts = [""],
        n_results = 100,
        where = filters
    )

    return book_results


    

@crud_router.post("/crud/create")
async def CREATE_book(cbi : CREATE_book_input):
    global book_index
    id = int(find_max_id(book_index)) + 1
    metadata_dict = {
        "author" : cbi.author,
        "country" : cbi.country,
        "language" : cbi.language,
        "year" : cbi.year,
        "id" : id
    }
    

    title = cbi.title
    

    book_index.add(
        documents = title,
        metadatas = metadata_dict,
        ids = [str(id)]
    )
    
    return {"message" : "Book added successfully!"}

@crud_router.put("/crud/update/{document_ud}")
def update_book(ubi : UPDATE_book_input):
    global book_index
    # Convert the updated data to a dictionary, excluding None values
    updated_data_dict = {key: value for key, value in ubi.updated_data.__dict__.items() if value is not None}
    
    if not updated_data_dict:
        raise HTTPException(status_code=400, detail="No valid fields provided for update.")

    # Update the specific document by its metadata ID
    book_index.update(
        where={"metadata.id": ubi.document_id},
        set=updated_data_dict
    )

    return {"message": "Book updated successfully."}

@crud_router.delete("/crud/delete/{document_id}")
async def DELETE_book(dbi : DELETE_book_input):
    global book_index
    book_index.delete(where = {"metadatas.id" : dbi.document_id})
    return {"message" : "Deleted book successfully"}


#SEARCHES:
    ## KEYWORD SEARCH IS ALREADY THE READ_book FUNCTION

#COSINE SIMILARITY:
@cosine_similarity_router.get("/cosine_similarity")
async def cosine_similarity_s(author : str = None, title : str = None, country : str = None, language : str = None, year : int = None):
    
    global book_index, embedding_model
    csbi = READ_book_input()
    csbi.title = title
    csbi.author = author
    csbi.country = country
    csbi.language = language
    csbi.year = year
    if csbi.title:
        query_embedding = embedding_model.encode(csbi.title)
    else:
        return {"message" : "please give me a title"}
    
    filters = {
        key: value
        for key, value in {
            "author": csbi.author,
            "country": csbi.country,
            "language": csbi.language,
            "year": csbi.year,
        }.items()
        if value is not None
    }

    result = book_index.query(
        query_embeddings = [query_embedding],
        n_results = 5,
        where = filters
    )

    return {"data" : result}

@app.on_event("shutdown")
async def delete_collection():
    global client
    client.delete_collection(name = "book_index")

app.include_router(crud_router, prefix = "/crud")
app.include_router(cosine_similarity_router, prefix = "/cosine_similarity")