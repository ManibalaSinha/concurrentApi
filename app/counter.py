import threading# to run multiple operations concurrently
class TaskCounter:#to keep related counter operations together
    def __init__(self):#Initializes new taskCounter obj.Every new counter needs initial vaue & synchronization
        self.counter = 0#cretae counter variable & set to zero. every new counter starts from zero
        # Synchronization strategies
        self.lock = threading.Lock()#creates normal thread lock.only 1 thread shd execute protected section at a time.
        self.rlock = threading.RLock()#create reentrant lock. allows same thread to acquire same lock more than once.
        self.semaphore = threading.Semaphore(1)#create semaphore with 1 available permit.allows only one thread to enter protected section at a time.
        # Store processed request IDs
        self.processed_requests = set()#create empty set. to remember which requests hav already been processed.  
        # Select active strategy
        self.strategy = "lock"#telling TaskCounter obj to use lcok based approach to protect shared data.
    def reset(self):#defines method to wipe counter;s state back to its initial values.
        with self.lock:#Acquires the lock.Prevents another thread from entering this protected section simultaneously.
            self.counter = 0#cretae counter variable & set to zero. every new counter starts from zero
            self.processed_requests.clear()#empties set of stored request id so old id's dont block new operations after a reset.  
            return self.counter #returns reset value (0) to caller.
    def set_strategy(self, strategy):#defines a method to dynamically swicth which synchronization the couter uses.
        allowed = ["lock", "rlock", "semaphore"] # list valid strategy name supported by this class.
        if strategy not in allowed: #Validates the input to fail fast and prevent the object from entering an invalid or broken state.
            raise ValueError("Invalid synchronization strategy")
        with self.lock:#Acquires the lock.Prevents another thread from entering this protected section simultaneously.
            self.strategy = strategy#Updates the active synchronization strategy.
    def increment(self):#defines method to increase counter.other parts of appln need a way to update counter.
        if self.strategy == "lock":
            with self.lock:#Acquires the lock.Prevents another thread from entering this protected section simultaneously.
                self.counter += 1#Adds one to the current counter.Updates shared data safely.
                return self.counter# Returns the updated value. API can send the new counter value to the client. 
        elif self.strategy == "rlock":
            with self.rlock:#Acquires the lock.Prevents another thread from entering this protected section simultaneously.
                self.counter += 1#Adds one to the current counter.Updates shared data safely.
                return self.counter# Returns the updated value. API can send the new counter value to the client. 
        elif self.strategy == "semaphore":#uses semaphore which manages an internal counter to allow specific number of threads to access resource concurrently.
            with self.semaphore:#acquires permit from semaphore before entering blk,& automatically releases it when blk exists.semaphore maintains internal counter.
                self.counter += 1#adds 1 to shared self.counter variable.performs actual increment while holding semaphore permit.
                return self.counter #returns updated counter value to caller. Captures & returns value before with blk exists and releases semaphore permit.
    def increment_once(self, request_id):#Accepts a request ID.Identifies each operation.
        # Protect both the request ID and counter update
        with self.lock:#Acquires lock. Protects counter and request records together 
            if request_id in self.processed_requests:#Checks whether request exists. Detects duplicate  
                return self.counter, False#Returns existing count. Avoids a second increment 
            self.counter += 1   #  Increments count. Performs update      
            self.processed_requests.add(request_id)#Records request ID. Prevents future duplicates 
            return self.counter, True#Returns successful result. Confirms new update 
    def get_value(self):#Reads the counter value.Reading shared data should use the same synchronization mechanism as writing it.
        with self.lock:#Acquires lock. Protects counter and request records together 
            return self.counter#Returns successful result
task_counter = TaskCounter()#Creates one counter object.Other modules can import and use the same counter object.
