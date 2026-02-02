from fastapi import FastAPI
from pydantic import BaseModel
from typing import List


import time
from app.database import init_db, log_request_response


from app.logic import largest_rectangle

app = FastAPI()


init_db()


class MatrixRequest(BaseModel):
    matrix: List[List[int]]


@app.get("/")
def root():
    return {"status": "Largest Rectangle API is running"}


@app.post("/largest-rectangle")
def get_largest_rectangle(request: MatrixRequest):
    start_time = time.time()

    number, area = largest_rectangle(request.matrix)

    end_time = time.time()
    turnaround_ms = (end_time - start_time) * 1000

    response = {
        "number": number,
        "area": area
    }

    log_request_response(
        request=request.matrix,
        response=response,
        turnaround_ms=turnaround_ms
    )

    return response


# class MatrixRequest(BaseModel):
#     matrix: List[List[int]]


# @app.post("/largest-rectangle")
# def get_largest_rectangle(request: MatrixRequest):
#     number, area = largest_rectangle(request.matrix)
#     return {
#         "number": number,
#         "area": area
#     }

# @app.get("/")
# def root():
#     return {"status": "API running"}

