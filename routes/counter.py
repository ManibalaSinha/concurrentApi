from fastapi import APIRouter, HTTPException#APIRouter Creates a group of related API endpoints.HTTPException Returns HTTP errors.

from app.schemas import IncrementRequest#Imports the request validation model.
from app.service import counter_service#Imports the business logic object.
from app.counter import task_counter
router = APIRouter()# Creates a router. Keeps counter-related API endpoints together instead of placing everything in `main.py`.

@router.post("/increment")#Creates a POST endpoint.POST is appropriate for an operation that changes application state.

def increment(request: IncrementRequest):#Defines endpoint function,request Receives client data,IncrementRequest Validates incoming data   

    return counter_service.increment(request.request_id)#counter_service.increment call business logic
@router.get("")
def read_counter():
    return counter_service.read()

@router.post("/reset")#Registers a POST endpoint    
def reset_counter():
    return counter_service.reset()
@router.post("/strategy")
def change_strategy(strategy: str):
    try:#Executes potentially falling code.
        task_counter.set_strategy(strategy)
        return {
            "message": "Strategy updated",
            "strategy": strategy        }
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)        )
