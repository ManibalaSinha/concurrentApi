from app.counter import task_counter#Imports the shared counter object. The service needs access to the counter operations.
class CounterService:#Defines a business logic class. We separate application rules from HTTP handling.
    def increment(self, request_id):#Calls the counter's idempotency method. We need to know whether the request was already processed.

        value, updated = task_counter.increment_once(request_id)#value :Current counter.update:Whether a new increment happened. 
        return { #receives two return values:
            "counter": value, 
            "updated": updated        }#Returns a dictionary that FastAPI can convert to JSON.
    def read(self):
        return {
            "counter": task_counter.get_value()}#Reads the current counter.We don't want every API route to access the internal counter directly.
    def reset(self):
        return {
            "counter": task_counter.reset()        }#Resets the counter to zero. Useful for testing and controlled benchmarking.
counter_service = CounterService()# Creates one service instance. Why: Routes can import and reuse the service
