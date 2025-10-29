from pydantic import BaseModel, validator

class CREATE_book_input(BaseModel):
    author : Optional[str] = None
    title : Optional[str] = None
    country : Optional[str] = None
    language : Optional[str] = None
    year : Optional[int] = None

    class Config: 
        
        example_schema = {
            "example" : {
                "author" : "George Orwell",
                "title" : "1984", 
                "country" : "United States",
                "language" : "English",
                "year" : 1948
            }
        }


class READ_book_input(BaseModel):
    author : Optional[str] = None
    title : Optional[str] = None
    country : Optional[str] = None
    language : Optional[str] = None
    year : Optional[int] = None
    id : Optional[int] = None

class UPDATE_book_input(BaseModel):
    document_id : str
    updated_data :dict

class DELETE_book_input(BaseModel):
    document_id : str



