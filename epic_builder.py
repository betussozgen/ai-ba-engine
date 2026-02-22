from models import Epic, Story, Task


def build_epic(requirement: str) -> Epic:

    stories = []

    if "kayıt" in requirement.lower():
        registration_story = Story(
            title="User Registration",
            description="Allow users to register with email and password.",
            acceptance_criteria=[
                "User can enter email",
                "Email format is validated",
                "User can set password",
                "Error shown for invalid input"
            ],
            tasks=[
                Task("Create registration API", "Develop backend endpoint for registration."),
                Task("Create registration UI", "Develop frontend registration form."),
                Task("Add email validation", "Implement email validation logic.")
            ]
        )
        stories.append(registration_story)

    if "giriş" in requirement.lower():
        login_story = Story(
            title="User Login",
            description="Allow users to login using email and password.",
            acceptance_criteria=[
                "User can enter email",
                "User can enter password",
                "Error shown for invalid credentials"
            ],
            tasks=[
                Task("Create login API", "Develop backend login endpoint."),
                Task("Create login UI", "Develop frontend login form.")
            ]
        )
        stories.append(login_story)

    epic = Epic(
        title="User Management",
        description="Handles user registration and authentication.",
        stories=stories
    )

    return epic