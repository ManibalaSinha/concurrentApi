from fastapi import APIRouter, HTTPException#APIRouter Creates a group of related API endpoints.HTTPException Returns HTTP errors.

from app.schemas import IncrementRequest#Imports the request validation model.
from app.service import counter_service#Imports the business logic object.
from app.counter import task_counter # to manage counter's strategy.
router = APIRouter()# Creates a router. Keeps counter-related API endpoints together instead of placing everything in `main.py`.

@router.post("/increment")#Creates a POST endpoint.POST is appropriate for an operation that changes application state.

def increment(request: IncrementRequest):#Defines endpoint function,request Receives client data,IncrementRequest Validates incoming data   

    return counter_service.increment(request.request_id)#counter_service.increment call business logic
@router.get("")#registers GET route at the router's base path.
def read_counter(): #defines fn to handle get requests.
    return counter_service.read()#fetches and returns the current value of the counter.

@router.post("/reset")#Registers a POST route at reset endpoint    
def reset_counter(): # defines function to handle reset request.
    return counter_service.reset()# resets counter back to its starting state and returns response.
@router.post("/strategy") #Registers a POST route at the /strategy path.
def change_strategy(strategy: str): #Defines the function, expecting a strategy parameter as a string.
    try:#Executes potentially falling code.to test code that might raise an error.
        task_counter.set_strategy(strategy)#Attempts to update the counter's counting strategy.

        return {
            "message": "Strategy updated",
            "strategy": strategy}#Returns a JSON confirmation message with the new strategy if the update succeeds.

    except ValueError as error:#Catches a ValueError if an invalid strategy name was passed.

        raise HTTPException(#Creates HTTP error
            status_code=400,#Bad Request
            detail=str(error)        )#Stops execution and sends a 400 Bad Request error back to the client along with the error message.

