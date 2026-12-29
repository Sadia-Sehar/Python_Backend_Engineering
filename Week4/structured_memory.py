#using json dump/load
# # import json

# student={
#     "name": "Sana",
#     "age": 16,
#     "subjects": ["Maths", "Physics", "CS"],
#     "active": True
#     }

# with open("student.json", "w") as f:
#     json.dump(student,f, indent=2)

# with open("student.json", "r") as f:
#     loaded=json.load(f)

# print(loaded["name"], "studies", loaded["subjects"])

#using json dumps()/loads()
import json

student={
    "name": "Sana",
    "age": 16,
    "subjects": ["Maths", "Physics", "CS"],
    "active": True
    }

with open("student.json", "w") as f:
    f.write(json.dumps(student))

with open("student.json", "r") as f:
    content=f.readline()
    loaded=json.loads(content)

print(loaded["name"], "studies", loaded["subjects"])