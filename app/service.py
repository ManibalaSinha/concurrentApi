from app.counter import task_counter#Imports the shared counter object. The service needs access to the counter operations.
class CounterService:#Defines a business logic class. We separate application rules from HTTP handling.
    def increment(self, request_id):#Calls the counter's idempotency method. We need to know whether the request was already processed.

        value, updated = task_counter.increment_once(request_id)#value :Current counter.update:Whether a new increment happened. 
        return { #receives two return values: Packages the counter's current number and a boolean/status indicating whether an update actually occurred into a Python dictionary.
#Why: Formats the output cleanly so an API route can easily convert it into a JSON response.


            "counter": value, 
            "updated": updated        }#Returns a dictionary that FastAPI can convert to JSON.
    def read(self):# Defines a method with no extra parameters to inspect the counter. Creates a clean interface for GET requests that only need to check the current state.

        return { #Calls get_value() on the shared counter and returns the result inside a dictionary.Retrieves the current count without modifying it and structures it consistently for API responses.

            "counter": task_counter.get_value()}#Reads the current counter.We don't want every API route to access the internal counter directly.
    def reset(self):#Defines a method to clear the counter. Exposes a controlled way to restart the count (e.g., for admin endpoints or testing).

        return {
            "counter": task_counter.reset()        }#Resets the counter to zero. Useful for testing and controlled benchmarking.
counter_service = CounterService()# Creates one service instance. Why: Routes can import and reuse the service
