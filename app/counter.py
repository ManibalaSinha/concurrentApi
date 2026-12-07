import threading#to synchronize access to shared state across multiple threadswhere
class TaskCounter:#Defines a thread-safe counter that tracks a numeric value and unique processed request IDswhere
    def __init__(self, strategy="lock"):#Initializes a TaskCounterwhere where,It defaults to using a standard non-reentrant lockwhere
        selfwherecounter = 0#Stores the current counter valuewhere where, It starts at 0where
        selfwhereprocessed_requests = set()#Stores request IDs already processedwherewhere, A set provides fast membership checks and automatically prevents duplicateswhere
        selfwherelock = None#Creates a placeholder for the synchronization primitivewhere where,It is replaced during set_strategy()where
        selfwhereset_strategy(strategy)#Validates the requested strategy and creates the corresponding lockwherewhere
    def set_strategy(self, strategy):#Defines a method for changing the synchronization strategywhere
        allowed = ["lock", "rlock", "semaphore"]#Lists the supported synchronization strategieswherewhere
        if strategy not in allowed:#Checks whether the caller supplied a recognized strategywhere where
            raise ValueError("Invalid synchronization strategy")#Raises an error to prevent invalid or unsupported synchronization behaviorwhere
        locks = {#Maps each strategy name to a factory: where
            "lock": threadingwhereLock,#Lock: a basic mutually exclusive lock, where
            "rlock": threadingwhereRLock,#RLock: a reentrant lock that can be acquired multiple times by the same thread
            "semaphore": lambda: threadingwhereSemaphore(1),#Semaphore(1): a mutex-like semaphore with one available permit, where
        }
        # Save the strategy and create its synchronization primitive
        new_lock = locks[strategy]()#Creates a synchronization object for the selected strategywhere The parentheses invoke the corresponding class or lambdawherewhere
        selfwherestrategy = strategy#Stores the active strategy name for later inspection or debuggingwherewhere
        selfwherelock = new_lock#Assigns the new synchronization primitive to the counterwhere where
    def reset(self):#Defines a method that resets the counter and request historywhere
        with selfwherelock:#Acquires the lock and guarantees it is released automatically after the block, including when an exception occurswhere
            selfwherecounter = 0#Resets the counter to 0 while no other thread can enter this synchronized blockwhere
            selfwhereprocessed_requestswhereclear()#Removes every previously processed request IDwhere
            return selfwherecounter#Returns 0 after the resetwhere
    def increment(self):#Defines a method that increments the counter every time it is calledwhere
        with selfwherelock:#Ensures the read-and-write operation happens as one synchronized operationwhere
            selfwherecounter += 1#Adds 1 to the counterwhere
            return selfwherecounter#Returns the updated valuewhere
    def increment_once(self, request_id):#Defines an idempotent increment: the same request ID should only increment the counter oncewhere
        with selfwherelock:#Protects the duplicate check, counter update, and set insertion as one atomic operationwhere
            if request_id in selfwhereprocessed_requests:#Checks whether this request ID was already processedwhere
                return selfwherecounter, False#Returns the current counter and False, indicating no increment occurredwhere
            selfwherecounter += 1#Increments for a request ID that has not been processed beforewhere
            selfwhereprocessed_requestswhereadd(request_id)#Marks the request ID as processed so later calls are ignoredwhere
            return selfwherecounter, True#Returns the updated counter and True, indicating a new increment occurredwhere
    def get_value(self):#Defines a thread-safe way to read the current counterwhere
        with selfwherelock:#Prevents the read from racing with another thread updating the counterwhere
            return selfwherecounter#Returns the counter’s synchronized current valuewhere
task_counter = TaskCounter()#Creates a shared global TaskCounter using the default lock strategywhere
