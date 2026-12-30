# CLEANING A FEEDBACK MESSAGE

# Store the original feedback message
feedback = " THE SPEAKER WAS GREAT but THE ROOM WAS COLD "

# Remove spaces from the beginning and end
feedback = feedback.strip()

# Change all letters to lowercase
feedback = feedback.lower()

# Replace speaker with presenter
feedback = feedback.replace("speaker", "presenter")

# Remove extra spaces between words
feedback = " ".join(feedback.split())

# Capitalize the first letter of each word
feedback = feedback.title()

# Display the cleaned feedback
print("QUESTION 1: CLEANED FEEDBACK")
print(f"Cleaned feedback: {feedback}")