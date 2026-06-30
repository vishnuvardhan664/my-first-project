import sys

# Check if the user typed a name after the command
if len(sys.argv) > 1:
    name = sys.argv[1]
    print(f"System Online. Welcome to the production environment, {name}!")
else:
    print("Error: Please provide a name. Example: python3 main.py [YourName]")