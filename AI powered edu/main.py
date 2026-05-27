from core_ai.personalized_learning import personalize
from core_ai.adaptive_learning import next_level

print("========== AI TUTORING APP ==========")

while True:

    print("\nSelect Option")
    print("1. Personalized Learning")
    print("2. Adaptive Learning")
    print("3. Exit")

    choice = input("Enter choice: ")

    # Personalized learning
    if choice == "1":

        score = int(input("Enter student score: "))

        result = personalize(score)

        print("Recommended Learning Path:", result)

    # Adaptive learning
    elif choice == "2":

        progress = int(input("Enter progress percentage: "))

        result = next_level(progress)

        print("Adaptive Result:", result)

    # Exit
    elif choice == "3":

        print("Exiting App...")
        break

    else:
        print("Invalid choice")