import threading#to synchronize access to shared state across multiple threadswhere
class TaskCounter:#Defines a thread-safe counter that tracks a numeric value and unique processed request IDswhere
    def __init__(self, strategy="lock"):#Initializes a TaskCounter where,It defaults to using a standard non-reentrant lockwhere
        self.counter = 0#Stores the current counter value, where, It starts at 0where
        self.processed_requests = set()#Stores request IDs already processed,where, A set provides fast membership checks and automatically prevents duplicateswhere
        self.lock = None#Creates a placeholder for the synchronization primitivewhere where,It is replaced during set_strategy()where
        self.set_strategy(strategy)#Validates the requested strategy and creates the corresponding lockwherewhere
    def set_strategy(self, strategy):#Defines a method for changing the synchronization strategy,where
        allowed = ["lock", "rlock", "semaphore"]#Lists the supported synchronization strategies,where
        if strategy not in allowed:#Checks whether the caller supplied a recognized strategy, where
            raise ValueError("Invalid synchronization strategy")#Raises an error to prevent invalid or unsupported synchronization behavior,where
        locks = {#Maps each strategy name to a factory: where
            "lock": threading.Lock,#Lock: a basic mutually exclusive lock, where
            "rlock": threading.RLock,#RLock: a reentrant lock that can be acquired multiple times by the same thread
            "semaphore": lambda: threading.Semaphore(1),#Semaphore(1): a mutex-like semaphore with one available permit, where
        }
        # Save the strategy and create its synchronization primitive
        new_lock = locks[strategy]()#Creates a synchronization object for the selected strategy,where The parentheses invoke the corresponding class or lambda,where
        self.strategy = strategy#Stores the active strategy name for later inspection or debugging,where
        self.lock = new_lock#Assigns the new synchronization primitive to the counter, where
    def reset(self):#Defines a method that resets the counter and request history,where
        with self.lock:#Acquires the lock and guarantees it is released automatically after the block, including when an exception occurs,where
            self.counter = 0#Resets the counter to 0 while no other thread can enter this synchronized block,where
            self.processed_requests.clear()#Removes every previously processed request ID,where
            return self.counter#Returns 0 after the reset,where
    def increment(self):#Defines a method that increments the counter every time it is called,where
        with self.lock:#Ensures the read-and-write operation happens as one synchronized operation ,where
            self.counter += 1#Adds 1 to the counter,where
            return self.counter#Returns the updated value,where
    def increment_once(self, request_id):#Defines an idempotent increment: the same request ID should only increment the counter once,where
        with self.lock:#Protects the duplicate check, counter update, and set insertion as one atomic operation,where
            if request_id in self.processed_requests:#Checks whether this request ID was already processed,where
                return self.counter, False#Returns the current counter and False, indicating no increment occurred,where
            self.counter += 1#Increments for a request ID that has not been processed before,where
            self.processed_requests.add(request_id)#Marks the request ID as processed so later calls are ignored,where
            return self.counter, True#Returns the updated counter and True, indicating a new increment occurred,where
    def get_value(self):#Defines a thread-safe way to read the current counter,where
        with self.lock:#Prevents the read from racing with another thread updating the counter,where
            return self.counter#Returns the counter’s synchronized current value,where
task_counter = TaskCounter()#Creates a shared global TaskCounter using the default lock strategy,where
