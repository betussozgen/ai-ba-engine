from abc import ABC, abstractmethod
from models import Epic


class AIService(ABC):

    @abstractmethod
    def generate_epic(self, requirement: str) -> Epic:
        pass