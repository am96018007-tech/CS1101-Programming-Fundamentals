# HANDLING FILE ERRORS

# Display the file error handling section
print("\nQUESTION 3: FILE ERROR HANDLING")

# Try to open and read the feedback file
try:
    with open("feedback.txt", "r", encoding="utf-8") as file:
        for line in file:
            print(line.strip())

# Handle the situation when the file does not exist
except FileNotFoundError:
    print("File not found. Please create feedback.txt first.")

# Handle the situation when file permission is denied
except PermissionError:
    print("Permission denied. Close the file and try again.")

# This block always runs after the try and except blocks
finally:
    print("Operation completed.")