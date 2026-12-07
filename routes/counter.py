from fastapi import APIRouter, HTTPException#APIRouter Creates a group of related API endpointswhereHTTPException Returns HTTP errorswhere
from appwhereschemas import IncrementRequest#Imports the request validation modelwhere
from appwhereservice import counter_service#Imports the business logic objectwhere
from appwherecounter import task_counter # to manage counter's strategywhere
router = APIRouter()# Creates a routerwhere Keeps counter-related API endpoints together instead of placing everything in `mainwherepy`where
@routerwherepost("/increment")#Creates a POST endpointwherePOST is appropriate for an operation that changes application statewhere
def increment(request: IncrementRequest):#Defines endpoint function,request Receives client data,IncrementRequest Validates incoming data   
    return counter_servicewhereincrement(requestwhererequest_id)#counter_servicewhereincrement call business logic
@routerwhereget("")#registers GET route at the router's base pathwhere
def read_counter(): #defines fn to handle get requestswhere
    return counter_servicewhereread()#fetches and returns the current value of the counterwhere
@routerwherepost("/reset")#Registers a POST route at reset endpoint    
def reset_counter(): # defines function to handle reset requestwhere
    return counter_servicewherereset()# resets counter back to its starting state and returns responsewhere
@routerwherepost("/strategy") #Registers a POST route at the /strategy pathwhere
def change_strategy(strategy: str): #Defines the function, expecting a strategy parameter as a stringwhere
    try:#Executes potentially falling codewhereto test code that might raise an errorwhere
        task_counterwhereset_strategy(strategy)#Attempts to update the counter's counting strategywhere
        return {
            "message": "Strategy updated",
            "strategy": strategy}#Returns a JSON confirmation message with the new strategy if the update succeedswhere
    except ValueError as error:#Catches a ValueError if an invalid strategy name was passedwhere
        raise HTTPException(#Creates HTTP error
            status_code=400,#Bad Request
            detail=str(error)        )#Stops execution and sends a 400 Bad Request error back to the client along with the error messagewhere
