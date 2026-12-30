# CS 1101 - Programming Fundamentals
# Unit 7 Assignment: University Workshop Feedback Manager


# QUESTION 1: STRING MANIPULATION

# Store the original workshop feedback
feedback = " THE SPEAKER WAS GREAT but THE ROOM WAS COLD "

# Remove spaces from the beginning and end
feedback = feedback.strip()

# Convert all letters to lowercase
feedback = feedback.lower()

# Replace the word speaker with presenter
feedback = feedback.replace("speaker", "presenter")

# Remove extra spaces between words
feedback = " ".join(feedback.split())

# Convert the first letter of each word to uppercase
feedback = feedback.title()

# Display the cleaned feedback using an f-string
print("QUESTION 1: CLEANED FEEDBACK")
print(f"Cleaned feedback: {feedback}")


# QUESTION 2: WRITING, READING, AND APPENDING FILES

# Create a list containing three feedback messages
feedback_list = [
    feedback,
    "The Workshop Activities Were Helpful And Easy To Follow",
    "The Examples Were Clear And Great For Beginners"
]

# Open feedback.txt in write mode and save each message on a new line
with open("feedback.txt", "w", encoding="utf-8") as file:
    for message in feedback_list:
        file.write(message + "\n")

# Display the original feedback messages
print("\nQUESTION 2: ORIGINAL FEEDBACK")

# Read and display each feedback message
with open("feedback.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())

# Create one additional feedback message
new_feedback = "The Presenter Answered Questions Clearly"

# Open the file in append mode and add the new message
with open("feedback.txt", "a", encoding="utf-8") as file:
    file.write(new_feedback + "\n")

# Display all four updated feedback messages
print("\nUPDATED FEEDBACK")

# Read and display the updated feedback file
with open("feedback.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())


# QUESTION 3: EXCEPTION HANDLING

print("\nQUESTION 3: FILE ERROR HANDLING")

# Try to open and read the feedback file
try:
    with open("feedback.txt", "r", encoding="utf-8") as file:
        for line in file:
            print(line.strip())

# Handle the error if the file does not exist
except FileNotFoundError:
    print("File not found. Please create feedback.txt first.")

# Handle the error if permission to access the file is denied
except PermissionError:
    print("Permission denied. Close the file and try again.")

# This block always executes after the try and except blocks
finally:
    print("Operation completed.")


# QUESTION 4: CREATING THE WORKSHOP FEEDBACK SUMMARY

print("\nQUESTION 4: WORKSHOP FEEDBACK SUMMARY")

# Open feedback.txt and read all feedback messages
with open("feedback.txt", "r", encoding="utf-8") as file:
    feedback_lines = file.readlines()

# Count the total number of feedback messages
total_feedback = len(feedback_lines)

# Initialize the counter for feedback mentioning great
great_count = 0

# Check each feedback message for the word great
for line in feedback_lines:
    if "great" in line.lower():
        great_count += 1

# Write the feedback summary into summary.txt
with open("summary.txt", "w", encoding="utf-8") as file:
    file.write("=== Workshop Feedback Summary ===\n")
    file.write(f"Total Feedback: {total_feedback}\n")
    file.write(f"Mentions of 'Great': {great_count}\n")

# Display the same summary on the console using f-strings
print(
    f"=== Workshop Feedback Summary ===\n"
    f"Total Feedback: {total_feedback}\n"
    f"Mentions of 'Great': {great_count}"
)