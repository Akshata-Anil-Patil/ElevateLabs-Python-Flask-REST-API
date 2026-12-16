from  flask import Flask,request

app=Flask(__name__)

@app.route("/")
def home():
    return "Hello! My first Flask application."

users=[
    {"id":1,"name":"Akshata"},
    {"id":2,"name":"Rahul"}
]

@app.route("/users",methods=["GET"])
def get_users():
    return users

@app.route("/users",methods=["POST"])
def add_user():
    new_user=request.json
    users.append(new_user)
    return {"message": "User added successfully!"}


@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    updated_data=request.json

    for user in users:
        if user["id"]==user_id:
            user["name"]=updated_data["name"]
            return {"message": "User updated successfully!"}
    return {"message": "User not found"},404


@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    for user in users:
        if user["id"]==user_id:
            users.remove(user)
            return {"message": "User deleted successfully"}
    return {"message": "User not found"},404