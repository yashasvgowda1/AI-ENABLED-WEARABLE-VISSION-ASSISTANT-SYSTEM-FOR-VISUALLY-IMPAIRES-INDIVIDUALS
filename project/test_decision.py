from decision import DecisionMaker

objects = [
    {"name": "person"},
    {"name": "chair"},
    {"name": "laptop"}
]

texts = [
    {"text": "AI"},
    {"text": "Laboratory"}
]

brain = DecisionMaker()

message = brain.create_message(objects, texts)

print(message)