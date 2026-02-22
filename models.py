from dataclasses import dataclass
from typing import List


@dataclass
class Task:
    title: str
    description: str


@dataclass
class Story:
    title: str
    description: str
    acceptance_criteria: List[str]
    tasks: List[Task]


@dataclass
class Epic:
    title: str
    description: str
    stories: List[Story]