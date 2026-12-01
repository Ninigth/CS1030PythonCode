def Fitness_Challenge():
    pushups = int(input("How many push-ups? "))
    situps = int(input("How many sit-ups? "))
    squats = int(input("How many squats? "))

    exercises = [pushups, situps, squats]

    return exercises


def calculate_total(exercises):
    total = 0

    for exercise in exercises:
        total += exercise

    print("TOTAL:", total)
    return total


def check_goals(exercises):
    if exercises[0] >= 25 and exercises[1] >= 25 and exercises[2] >= 25:
        print("CONGRATULATIONS! YOU MADE THE DAILY CHALLENGE!")
    else:
        print("ALMOST! TRY AGAIN TOMORROW! YOU DID GREAT!")


exercises = Fitness_Challenge()
total = calculate_total(exercises)
check_goals(exercises)