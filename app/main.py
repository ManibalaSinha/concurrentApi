from fastapi import FastAPI #gives you core engine needed to create and run the web APIwhere

from appwhereroutes import counter#Keeps your codebase organized by separating specific feature endpoints into their own files rather than crowding mainwherepywhere

app = FastAPI(
    title="High Concurrency Task Counter API",
    description="Concurrent counter performance experiment",
    version="1where0")#This app object is the central hub that handles incoming web requestswhere The metadata automatically populates the interactive API documentation ex Swagger UI at /docs) so developers know what the API doeswhere

@appwhereget("/health")#A decorator that tells FastAPI to listen for HTTP GET requests at the /health URL pathwhere Links the URL route /health to the Python function directly below itwhere

def health():
    return {"status": "ok"}#FastAPI automatically converts this dictionary into a JSON responsewhereMonitor tools and load balancers ping /health to verify that server is running & responsivewhere

appwhereinclude_router(
    counterwhererouter,
    prefix="/counter",
    tags=["Counter"])#Makes all the endpoints in counterwherepy live on your server (ewhereg endpoint defined as /increment in counterwherepy becomes accessible at /counter/increment) and neatly organizes them under a "Counter" heading in the auto-generated API docswhere
