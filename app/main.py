from fastapi import FastAPI #gives you core engine needed to create and run the web API.

from app.routes import counter#Keeps your codebase organized by separating specific feature endpoints into their own files rather than crowding main.py.

app = FastAPI(
    title="High Concurrency Task Counter API",
    description="Concurrent counter performance experiment",
    version="1.0")#This app object is the central hub that handles incoming web requests. The metadata automatically populates the interactive API documentation (such as Swagger UI at /docs) so developers know what the API does.

@app.get("/health")#A decorator that tells FastAPI to listen for HTTP GET requests at the /health URL path. Links the URL route /health to the Python function directly below it.

def health():
    return {"status": "ok"}#FastAPI automatically converts this dictionary into a JSON response ({"status": "ok"}). Monitoring tools and load balancers ping /health to verify that the server is running and responsive.

app.include_router(
    counter.router,
    prefix="/counter",
    tags=["Counter"])#Makes all the endpoints in counter.py live on your server (e.g., an endpoint defined as /increment in counter.py becomes accessible at /counter/increment) and neatly organizes them under a "Counter" heading in the auto-generated API docs.
