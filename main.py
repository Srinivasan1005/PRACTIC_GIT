from fastapi import FastAPI,Form,Body,File,UploadFile
from pydantic1 import General,location
app=FastAPI()

#Srinivasan dev2 well well well


@app.get('/basic')
def checking():
    a={'1','2','3','4'}# it will many datas becuse the Return jssonresponce() it convert in the format
    return a

# normal parameter for get /basic1/10 done
@app.get('/basic1/{id}/')
def normalparameter(id:int):
    return f"the id is {id}"

# querry parameters using get 
@app.get('/basic2')
def queryparameter(id:int,name:str):
    return f"the id is {id} and name is {name}"

# post with out pydantic ## here we didnt create any front check only Swaager UI
@app.post('/details')
def details(id: int, name: str):
    return {
        "Json":"details",
        "id":id,
        "name":name,
    }

# post with pydantic ## here we didnt create any front check only Swaager UI
@app.post('/pydantic')
def Pydantic2(data: General):
    return {
        "Json":"details",
        "id":data.id,
        "name":data.name,
        "price":data.price
    }
    
# post with nested pydantic 
# ## here we didnt create any front check only Swaager UI

@app.post('/pydantic2')
def Pydantic_N(data: location):
    return {
        "Json":"details",
        "location":data.location1,
        "id":data.gen.id,
        "name":data.gen.name,
        "price":data.gen.price,
        
    }

# basic form with out validation
@app.post('/form')
def formdata(username: str=Form(...),password: str=Form(...)):
    return {
        "json":"data",
        "username":username,
        "message":"Thank for register"
        
    }

# to get the plain text data generally they only get the Json data 
# key wor is called as the body
@app.post('/text')
def textdata(Text: str=Body(...,media_type="text/plain")):
    return {
        "text":"data",
        "Text":Text,
       
     }

#to get the File upload And basic check the File>name and file>type
@app.post('/file')
def filedata(file: UploadFile=File(...)):
    return {
        "filetype":"file",
        "filename":file.filename,
        "filetype":file.content_type,
        }

import httpx
import time
import asyncio
#ASYNC topic 
#sync
JOKE_URL = "https://official-joke-api.appspot.com/random_joke"  #joke create api 
@app.get("/jokes-sync")
def get_jokes_sync():
    start = time.time()
    jokes = []
    with httpx.Client() as client:
        for _ in range(10):
            resp = client.get(JOKE_URL)
            data = resp.json()
            jokes.append(f"{data['setup']} - {data['punchline']}")
    elapsed = time.time() - start

    return {
        "mode": "sync",
        "elapsed_time_sec": round(elapsed, 3),
        "jokes": jokes,
    }

@app.get("/jokes-async")
async def get_jokes_async():
    start = time.time()
    jokes = []
    async with httpx.AsyncClient() as client:
        tasks = [client.get(JOKE_URL) for _ in range(10)]
        responses = await asyncio.gather(*tasks)

        for resp in responses:
            data = resp.json()
            jokes.append(f"{data['setup']} - {data['punchline']}")
    
    elapsed = time.time() - start

    return {
        "mode": "sync",
        "elapsed_time_sec": round(elapsed, 3),
        "jokes": jokes,
    }