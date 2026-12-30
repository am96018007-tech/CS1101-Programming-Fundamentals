# CREATING A FEEDBACK SUMMARY

# Display the summary section
print("\nQUESTION 4: WORKSHOP FEEDBACK SUMMARY")

# Open feedback.txt and read all feedback messages
with open("feedback.txt", "r", encoding="utf-8") as file:
    feedback_lines = file.readlines()

# Count the total number of feedback messages
total_feedback = len(feedback_lines)

# Start the Great counter at zero
great_count = 0

# Check each feedback message for the word great
for line in feedback_lines:
    if "great" in line.lower():
        great_count += 1

# Open summary.txt in write mode and save the summary
with open("summary.txt", "w", encoding="utf-8") as file:
    file.write("=== Workshop Feedback Summary ===\n")
    file.write(f"Total Feedback: {total_feedback}\n")
    file.write(f"Mentions of 'Great': {great_count}\n")

# Display the final summary in the terminal
print("=== Workshop Feedback Summary ===")
print(f"Total Feedback: {total_feedback}")
print(f"Mentions of 'Great': {great_count}")