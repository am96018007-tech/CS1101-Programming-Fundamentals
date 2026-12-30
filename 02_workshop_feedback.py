

# Define the cleaned feedback message from Question 1
feedback = "The Presenter Was Great But The Room Was Cold"

# Create a list containing three feedback messages
feedback_list = [
    feedback,
    "The Workshop Activities Were Helpful And Easy To Follow",
    "The Examples Were Clear And Great For Beginners"
]

# Open feedback.txt in write mode and save the three messages
with open("feedback.txt", "w", encoding="utf-8") as file:
    for message in feedback_list:
        file.write(message + "\n")

# Display the original feedback messages
print("\nOriginal Feedback:")

# Read the three saved messages
with open("feedback.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())

# Create one additional feedback message
new_feedback = "The Presenter Answered Questions Clearly"

# Open the file in append mode and add the new message
with open("feedback.txt", "a", encoding="utf-8") as file:
    file.write(new_feedback + "\n")

# Display all four updated feedback messages
print("\nUpdated Feedback:")

# Read the updated file
with open("feedback.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())