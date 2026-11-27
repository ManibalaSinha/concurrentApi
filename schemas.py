from pydantic import BaseModel, Field#Imports Pydantic validation tools.We need to validate API request data.BaseModel Provides Pydantic validation.
class IncrementRequest(BaseModel):#define class and Name of the request model.
    request_id: str = Field(min_length=1, max_length=100)#request_id Field supplied by the client. Field Adds validation rules.
class CounterResponse(BaseModel):#Defines the expected response structure.We want to communicate 2 things:What is the current counter?Was this request responsible for a new update? 
    counter: int
    updated: bool
class StrategyRequest(BaseModel):#Defines a model for a synchronization strategy.It can be used when building a configuration API.
    strategy: str
