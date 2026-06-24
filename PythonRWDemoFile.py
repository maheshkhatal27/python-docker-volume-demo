file_name = "names.txt"

# Get name from user
name = input("Enter your name: ")

# Store name in file
with open(file_name, "a") as file:
    file.write(name + "\n")

print("Name saved successfully.")

# Ask user if they want to view contents
choice = input("Do you want to view all names? (yes/no): ")

if choice.lower() == "yes":
    print("\nContents of the file:")
    
    with open(file_name, "r") as file:
        contents = file.read()
        print(contents)
else:
    print("File contents not displayed.")