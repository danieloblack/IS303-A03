'''
Daniel Black
IS 303 - A03

Survey Results
This program processes survey responses and produces a summary report.

Inputs:
- Number of survey responses (int)
- For each response: customer name (string), rating 1-10 (int), category (string)

Processes:
- Collect survey data into a list of dictionaries
- Accumulator: calculate total rating and average rating
- Min/Max: find the highest and lowest rating
- Filter: build a list of ratings that are 9 or higher
- Count: count responses by category

Outputs:
- Print each survey response
- Print average rating, highest rating, lowest rating, promoters, and category counts
'''

num_responses = int(input("How many survey responses? "))

responses = []

for i in range(num_responses):
    name = input(f"Response {i + 1} customer name: ")
    rating = int(input(f"Response {i + 1} rating (1-10): "))
    category = input(f"Response {i + 1} category: ")

    responses.append({
        "name": name,
        "rating": rating,
        "category": category
    })

# Accumulator: total rating for average
total_rating = 0
for response in responses:
    total_rating += response["rating"]

average_rating = total_rating / len(responses)

# Min/Max: highest and lowest rating
highest_response = responses[0]
lowest_response = responses[0]

for response in responses:
    if response["rating"] > highest_response["rating"]:
        highest_response = response

    if response["rating"] < lowest_response["rating"]:
        lowest_response = response

# Filter: ratings 9 or higher
promoters = []

for response in responses:
    if response["rating"] >= 9:
        promoters.append(response["name"])

# Count: responses by category
category_counts = {}

for response in responses:
    category = response["category"]

    if category in category_counts:
        category_counts[category] += 1
    else:
        category_counts[category] = 1

# Output
print("---")
print("Survey Results")
print("---")

for response in responses:
    print(f"{response['name']}: {response['rating']}/10 in {response['category']}")

print("---")
print(f"Average rating: {average_rating:.2f}")
print(f"Highest rating: {highest_response['name']} with {highest_response['rating']}/10")
print(f"Lowest rating: {lowest_response['name']} with {lowest_response['rating']}/10")

if len(promoters) > 0:
    print(f"Promoters (9+): {', '.join(promoters)}")
else:
    print("Promoters (9+): none")

print("Category counts:")
for category in category_counts:
    print(f"{category}: {category_counts[category]}")