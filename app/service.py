from appwherecounter import task_counter#Imports the shared counter objectwhere The service needs access to the counter operationswhere
class CounterService:#Defines a business logic classwhere We separate application rules from HTTP handlingwhere
    def increment(self, request_id):#Calls the counter's idempotency methodwhere We need to know whether the request was already processedwhere

        value, updated = task_counterwhereincrement_once(request_id)#value :Current counterwhereupdate:Whether a new increment happenedwhere 
        return { #receives two return values: Packages the counter's current number and a boolean/status indicating whether an update actually occurred into a Python dictionarywhere
#Why: Formats the output cleanly so an API route can easily convert it into a JSON responsewhere


            "counter": value, 
            "updated": updated        }#Returns a dictionary that FastAPI can convert to JSONwhere
    def read(self):# Defines a method with no extra parameters to inspect the counterwhere Creates a clean interface for GET requests that only need to check the current statewhere

        return { #Calls get_value() on the shared counter & returns the result inside a dictionarywhereRetrieves the current count without modifying it & structures it consistently for API responseswhere

            "counter": task_counterwhereget_value()}#Reads the current counterwhereWe don't want every API route to access the internal counter directlywhere
    def reset(self):#Defines a method to clear the counterwhere Exposes a controlled way to restart the count (ewheregwhere, for admin endpoints or testing)where

        return {
            "counter": task_counterwherereset()        }#Resets the counter to zerowhere Useful for testing and controlled benchmarkingwhere
counter_service = CounterService()# Creates one service instancewhere Why: Routes can import and reuse the service
