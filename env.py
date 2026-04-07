from typing import List
from pydantic import BaseModel

class Observation(BaseModel):
    text: str

class Action(BaseModel):
    response: str

class Reward(BaseModel):
    score: float


class TaskEnv:
    def __init__(self):
        self.tasks = [
            {"input": "Clean this text: HELLO   WORLD", "answer": "hello world"},
            {"input": "Classify: 'I love this product'", "answer": "positive"},
            {"input": "Summarize: AI is transforming the world", "answer": "ai transforms world"}
        ]
        self.index = 0

    def reset(self):
        self.index = 0
        return Observation(text=self.tasks[self.index]["input"])

    def step(self, action: Action):
        correct = self.tasks[self.index]["answer"]
        user = action.response.lower().strip()

        score = 1.0 if user == correct else 0.0

        self.index += 1
        done = self.index >= len(self.tasks)

        if not done:
            obs = Observation(text=self.tasks[self.index]["input"])
        else:
            obs = Observation(text="finished")

        return obs, Reward(score=score), done, {}

    def state(self):
        return self.index