from fastapi import FastAPI , HTTPException
import uvicorn
from string_ops import *
app = FastAPI()


@app.get("/reverse")
def get_revers_text(s:str):   
    return reverse_str(s)

@app.get("/uppercase{text}")
def get_upper_text(s:str):
    return to_upper(s)


@app.post("/remove-vowels")
def post_remove_vowels(s:str):
    return remove_vowels(s)

@app.post("/remove-every-third")
def posrt_remove_every_third(s):
    return remove_every_third(s)

@app.post("/letter-counts")
def post_letter_counts(s:str):
    return letter_counts_map(s)



























# l1=[{"username":"daniel","id":1},{"username":"ref","id":2}]

# @app.get("/")
# def get_all():
#     return l1

# @app.get("/user")
# def get_user(user_name:str):
#     return [user for user in l1 if user["username"]==user_name]

# @app.get("/user/{id}")
# def get_user_by_id(id:int):
#     return [user for user in l1 if user["id"]==id]



# @app.post("/user")
# def add_user_name(name,id):
#     data={"username":name,"password":id}
#     l1.append(data)
#     return data


