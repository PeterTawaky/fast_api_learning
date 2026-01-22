from fastapi import FastAPI

app=FastAPI()

# decorators
@app.get("/")
async def root():
    return {"message": "this is a get request"}

@app.post("/")
async def post():
    return {"message": "this is a post request"}
@app.post("/",description="this is a post request")
async def post():
    return {"message": "this is a post request"}
@app.put("/",deprecated=True)
async def put():
    return {"message": "this is a put request"}