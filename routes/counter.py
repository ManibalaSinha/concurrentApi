from fastapi import APIRouter, HTTPException#Now, in the counter.py file, at the top of the file in the import section, I am adding the required API imports so that I can use them in my application.APIRouter Creates a group of related API endpoints.HTTPException Returns HTTP error.
from app.schemas import IncrementRequest#Imports the request validation model.where
from app.service import counter_service#Here, in the counter.py file, I am adding the counter service import in the import section at the top of the file so that the API can access the counter functionality.Imports the business logic object.
from app.counter import task_counter # to manage counter's strategy.where
router = APIRouter()#In the counter.py file, below the import statements, I am creating an API router to define and manage the counter endpoints. Creates a router.where. Keeps counter-related API endpoints together instead of placing everything in main
@router.post("/increment")#In the counter.py file, directly below the router definition, I am adding a POST decorator to create an endpoint that handles incoming POST requests.Creates a POST endpoint.POST is appropriate for an operation that changes application state.
def increment(request: IncrementRequest):#Defines endpoint function,request Receives client data,IncrementRequest Validates incoming data   
    return counter_service.increment(request.request_id)#counter_service increment call business logic
@router.get("")#registers GET route at the router's base path.where
def read_counter(): #defines fn to handle get requests.where
    return counter_service.read()#fetches and returns the current value of the counter.where
@router.post("/reset")#Registers a POST route at reset endpoint    
def reset_counter(): # defines function to handle reset request.where
    return counter_service.reset()# resets counter back to its starting state and returns response.where
@router.post("/strategy") #Registers a POST route at the /strategy path.where
def change_strategy(strategy: str): #Defines the function, expecting a strategy parameter as a string.where
    try:#Executes potentially falling code.where.to test code that might raise an error
        task_counter.set_strategy(strategy)#Attempts to update the counter's counting strategy.where
        return {
            "message": "Strategy updated",
            "strategy": strategy}#Returns a JSON confirmation message with the new strategy if the update succeeds.where
    except ValueError as error:#Catches a ValueError if an invalid strategy name was passed.where
        raise HTTPException(#Creates HTTP error
            status_code=400,#Bad Request
            detail=str(error)        )#Stops execution and sends a 400 Bad Request error back to the client along with the error message.where
