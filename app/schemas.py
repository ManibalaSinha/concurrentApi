from pydantic import BaseModel, Field#Imports Pydantic validation tools.We need to validate API request data.BaseModel Provides Pydantic validation.
class IncrementRequest(BaseModel):#define class and Name of the request model.
    request_id: str = Field(min_length=1, max_length=100)#request_id Field supplied by the client. Field Adds validation rules.
class CounterResponse(BaseModel):#Defines the expected response structure.We want to communicate 2 things:What is the current counter?Was this request responsible for a new update? 
    counter: int#Defines a field named counter that must be an integer (int). Guarantees that the current count returned by the API is always a whole number.

    updated: bool# Defines a field named updated that must be a boolean (True or False). Tells the client whether the counter actually changed during this request (for example, False if a duplicate request_id was sent).

class StrategyRequest(BaseModel):#Defines a model for a synchronization strategy.It can be used when building a configuration API.
    strategy: str #Defines a required field named strategy that must be a string (str). Captures the name or type of strategy the client is requesting (such as "locking" or "atomic").

