"""Users: id, username, email, password, age, weight, height, goals
Workouts: id, user_id, plan_name, date, exercises, duration
Nutrition: id, user_id, date, meals, calories, macros
Progress: id, user_id, workout_id, sets, reps, weights, notes"""

from pydantic import BaseModel,EmailStr,Field
from typing import Annotated,Optional

class User(BaseModel):
    id:int
    username:str
    email:EmailStr
    password:Annotated[str,Field(...,gt=3,lt=10)]
    age:int=Field(gt=0)
    weight:int=Field(gt=0)
    height:int
    goals:Optional[str]

