from pydantic import BaseModel
from typing import List


class Issue(BaseModel):
    problem: str
    line: int
    solution: str


class ReviewOutput(BaseModel):
    issues: List[Issue]