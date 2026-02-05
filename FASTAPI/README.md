# FastAPI
- FastAPI is a modern, fast (high-performance), web framework for building APIs with Python based on standard Python type hints.
- The key features are:
    - Fast: Very high performance, on par with NodeJS and Go (thanks to Starlette and Pydantic). One of the fastest Python frameworks available.
    - Fast to code: Increase the speed to develop features by about 200% to 300%. *
    - Fewer bugs: Reduce about 40% of human (developer) induced errors. *
    - Intuitive: Great editor support. Completion everywhere. Less time debugging.
    - Easy: Designed to be easy to use and learn. Less time reading docs.
    - Short: Minimize code duplication. Multiple features from each parameter declaration. Fewer bugs.
    - Robust: Get production-ready code. With automatic interactive documentation.
    - Standards-based: Based on (and fully compatible with) the open standards for APIs: OpenAPI (previously known as Swagger) and JSON Schema.

## Installation
- Create and activate a virtual environment and then install FastAPI:
    - `pip install "fastapi[standard]"`
    - Note: Make sure you put "fastapi[standard]" in quotes to ensure it works in all terminals.

## Run your first api

```#Create a file main.py with:
from typing import Union
from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}
```
## Run it
    - Run the server with:
        - `fastapi dev main.py`

## Learning Objective
- Introduction to Fastapi
- Setup & Installation
- Your first api
- path parameters
- query parameters
- request body and pydantic models
- response models
- CRUD Operations
- Database integration
- Authentication & Security 
- File Upload
- Background tasks
- Websockets
- Testing
- Deployment