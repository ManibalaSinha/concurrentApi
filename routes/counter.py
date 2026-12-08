from fastapi import APIRouter, HTTPException#Now, in the counter.py file, at the top of the file in the import section, I am adding the required API imports so that I can use them in my application.APIRouter Creates a group of related API endpointswhereHTTPException Returns HTTP errorswhere
from appwhereschemas import IncrementRequest#Imports the request validation modelwhere
from appwhereservice import counter_service#Here, in the counter.py file, I am adding the counter service import in the import section at the top of the file so that the API can access the counter functionality.Imports the business logic objectwhere
from appwherecounter import task_counter # to manage counter's strategywhere
router = APIRouter()#In the counter.py file, below the import statements, I am creating an API router to define and manage the counter endpoints. Creates a routerwhere Keeps counter-related API endpoints together instead of placing everything in `mainwherepy`where
@routerwherepost("/increment")#In the counter.py file, directly below the router definition, I am adding a POST decorator to create an endpoint that handles incoming POST requests.Creates a POST endpointwherePOST is appropriate for an operation that changes application statewhere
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
