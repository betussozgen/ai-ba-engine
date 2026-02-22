from fake_ai_service import FakeAIService


def main():
    requirement = input("Requirement gir: ")

    ai = FakeAIService()

    epic = ai.generate_epic(requirement)

    print("\n===== EPIC =====")
    print("Title:", epic.title)
    print("Description:", epic.description)

    for story in epic.stories:
        print("\n--- STORY ---")
        print("Title:", story.title)
        print("Description:", story.description)

        print("Acceptance Criteria:")
        for ac in story.acceptance_criteria:
            print("-", ac)

        print("Tasks:")
        for task in story.tasks:
            print("-", task.title, ":", task.description)


if __name__ == "__main__":
    main()