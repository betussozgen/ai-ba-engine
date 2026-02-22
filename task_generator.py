from models import Task

def generate_tasks(analysis: dict) -> list:
    tasks = []

    if analysis.get("feature") == "User Registration":
        task = Task(
            title="Implement User Registration",
            description="Develop backend and frontend for user registration.",
            acceptance_criteria=[
                "User can register with email",
                "Email validation works",
                "Error shown for invalid email"
            ]
        )
        tasks.append(task)

    return tasks