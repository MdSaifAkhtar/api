from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

user_db ={
    1: {"name" : "saif ", "age" : 5},
    2: {"name" : "rahul ", "age" : 15},
    3: {"name" : "sam ", "age" : 35}
}

class User(BaseModel):
   
    name: str
    age: int    

@app.put("/user_db/data/vi/update{user_id}")
def update_user(user_id: int, user: User):
    if user_id in user_db:
        user_db[user_id] = user.dict()
        print(user_db)
        return {"message": "User updated successfully"}
    
    else:
        return {"message": "User not found"}

@app.delete("/user_db/data/vi/delete/{user_id}")
def delete_user(user_id: int):
    if user_id in user_db:
        del user_db[user_id]
        print(user_db)
        return {"message": "User deleted successfully"}
    return {"message": "User not found"}
