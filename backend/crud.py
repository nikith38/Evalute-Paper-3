from schemas import User_db
from sqlalchemy import select

#Users: id, username, email, password, age, weight, height, goals

def add_user(db,new_user):
    data=User_db(
        id=new_user.id,
        username=new_user.username,
        email=new_user.email,
        age=new_user.age,
        weight=new_user.weight,
        height=new_user.height,
        goals=new_user.goals
    )
    db.add(data)
    db.commit()
    return 200

def get_all_users(db):
    stmt = select(User_db)
    l=[]
    for row in db.execute(stmt):
        l.append([row.username])
    return l
