'''
Daniel Black
IS 303 - A03

Workout Log
This program logs workout sessions and produces fitness statistics.

Inputs:
- Number of workouts (int)
- For each workout: exercise type (string), duration in minutes (int), calories burned (int)

Processes:
- Collect workout data into a list of dictionaries
- Accumulator: calculate total calories and total duration
- Min/Max: find the longest workout
- Filter: build a list of workouts that burned 300 or more calories
- Count: count workouts by exercise type

Outputs:
- Print each workout
- Print total calories, average duration, longest workout, high calorie workouts, and exercise counts
'''

num_workouts = int(input("How many workouts? "))

workouts = []

for i in range(num_workouts):
    exercise_type = input(f"Workout {i + 1} exercise type: ")
    duration = int(input(f"Workout {i + 1} duration in minutes: "))
    calories = int(input(f"Workout {i + 1} calories burned: "))

    workouts.append({
        "exercise_type": exercise_type,
        "duration": duration,
        "calories": calories
    })

# Accumulator: total calories and duration
total_calories = 0
total_duration = 0

for workout in workouts:
    total_calories += workout["calories"]
    total_duration += workout["duration"]

average_duration = total_duration / len(workouts)

# Min/Max: longest workout
longest_workout = workouts[0]

for workout in workouts:
    if workout["duration"] > longest_workout["duration"]:
        longest_workout = workout

# Filter: workouts that burned 300 or more calories
high_calorie_workouts = []

for workout in workouts:
    if workout["calories"] >= 300:
        high_calorie_workouts.append(workout["exercise_type"])

# Count: workouts by exercise type
exercise_counts = {}

for workout in workouts:
    exercise_type = workout["exercise_type"]

    if exercise_type in exercise_counts:
        exercise_counts[exercise_type] += 1
    else:
        exercise_counts[exercise_type] = 1

# Output
print("---")
print("Workout Log")
print("---")

for workout in workouts:
    print(f"{workout['exercise_type']}: {workout['duration']} minutes, {workout['calories']} calories")

print("---")
print(f"Total calories burned: {total_calories}")
print(f"Average workout duration: {average_duration:.2f} minutes")
print(f"Longest workout: {longest_workout['exercise_type']} for {longest_workout['duration']} minutes")

if len(high_calorie_workouts) > 0:
    print(f"High calorie workouts (300+): {', '.join(high_calorie_workouts)}")
else:
    print("High calorie workouts (300+): none")

print("Exercise counts:")
for exercise_type in exercise_counts:
    print(f"{exercise_type}: {exercise_counts[exercise_type]}")