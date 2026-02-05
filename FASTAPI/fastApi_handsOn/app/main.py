from fastapi import FastAPI, HTTPException
from enum import Enum

app = FastAPI()

# get start with FastAPI
@app.get("/")
def read_root():
    return {"greeting": "Hola!!!",
            "message" : "Let's start FASTAPI integration."}
    

@app.get("/items/{item_id}")
def read_item(item_id : int, q: str = None): # type: ignore
    return {"item_id": item_id, "query" : q}

# Path Parameters (#path-parameters)
# Path Parameters are parts of the URL path that are variables

#basic path parameter
@app.get("/users/{user_id}")
def get_user(user_id:int):
    return {"user_id" : user_id}

#multiple path parameters
@app.get("/users/{user_id}/stream/{stream_id}")
def get_user_stream(user_id:int, stream_id:str):
    return {
        "user_id" : user_id,
        "stream" : stream_id
    }
    
#path parameter with ENUM
class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"
    
@app.get("/models/{model_name}")
def get_model(model_name: ModelName):
    if model_name == ModelName.alexnet:
        return {"model_name" : model_name, "description" : "A deep CNN that popularized deep learning by achieving breakthrough performance on ImageNet using ReLU activations and GPUs."}
    elif model_name.value == 'lenet':
        return {"model_name" : model_name, "description" : "One of the earliest CNN architectures, designed for handwritten digit recognition using simple convolution and pooling layers."}
    else:
        return {"model_name" : model_name, "description" : "A very deep CNN architecture that uses residual (skip) connections to overcome vanishing gradients and enable training of hundreds of layers."}
    

from pathlib import Path
 
#Path parameter with file path
@app.get("/files/{file_path}")
def read_file(file_path):
    path  = Path(file_path)
    
    # check if file exist
    if not path.exists():
        raise HTTPException(status_code=404, detail="File not found")
    
    
    # check if it's a file (not directory)
    if not path.is_file():
        raise HTTPException(status_code=404, detail="Path is not a file")
    
    try:
        content = path.read_text(encoding='utf-8')
        return {
            "file_path" : file_path,
            "content" : content
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))     
    
    
# Query parameter
# Query parameter are optional parameter that appears after ? in the url
# for example: http://127.0.0.1:8000/ops?ops_code=23&limit=45
from typing import Optional

@app.get('/ops')
def get_operational_info(ops_code:int, limit:int=30):
    return {"Ops_Code" : ops_code,
            "limit" : limit}
    


# Optional parameters
@app.get("/ops/{ops_id}")
def read_ops(ops_id:int, q : Optional[str] = None, short: bool = False):
    ops_itm  = {'ops_id':ops_id}
    if q:
        ops_itm.update({"q":q}) # type: ignore
    if not short:
        ops_itm.update({"description" : "This is highly operatinal sector."}) # type: ignore
    return ops_itm


# Required Parameter
@app.get("/secops/{ops_id}")
def read_ops_department(ops_id:int, department:str):
    return {
        "ops_id" : ops_id,
        "department" : department
    }
    
# multiple query parameters with defaults
@app.get('/search')
def search_users(
    q: Optional[str] = None,
    skip : int = 0,
    limit : int = 30,
    sort : str = "ascending"
):
    result = {
        "skip" : skip,
        "limit" : limit,
        "sort" : sort
    }
    if q:
        result.update({'q' : q})
        
    return result


# Request body and Pydantic models (#request-body)
# use Pydantic model to define request bodies with validation

from pydantic import BaseModel, Field, EmailStr
from typing import List
from datetime import datetime

# Basic pydantic model
class Item(BaseModel):
    name : str
    description : Optional[str] = None
    price: float
    tax: Optional[float] = None

@app.post('/items/')
def create_item(item: Item):
    item_dict = item.model_dump()
    if item.tax:
        price_with_tax = item.price + item.tax
        item_dict.update({"price_with_tax" : price_with_tax})
    return item_dict

# Advance pydantic model with validation
class User(BaseModel):
    username : str = Field(..., min_length=3, max_length=12)
    email : EmailStr
    full_name: Optional[str] = None
    age : int = Field(..., gt=0, lt=100)
    is_active : bool = True
    created_at : datetime = Field(default_factory=datetime.now)