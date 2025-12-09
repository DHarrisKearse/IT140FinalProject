# Dhandeaka Harris-Kearse

def show_instructions():
    print("Move commands: go South, go North, go East, go West")
    print("Type 'quit' to exit.")

#A dictionary for the simplified dragon text game
#The dictionary links a room to other rooms.
current_room = 'Great Hall'
rooms = {
        'Great Hall': {'south': 'Bedroom'},
        'Bedroom': {'north': 'Great Hall', 'east': 'Cellar'},
        'Cellar': {'west': 'Bedroom'}
}
print(f"You are currently in the {current_room}.")
show_instructions()
command = input("Enter your command: ").strip().lower()
while command != "quit":
    if command.startswith("go "):
        direction = command.split()[1]
        if direction in rooms[current_room]:
            next_room = rooms[current_room][direction]
            current_room = next_room
            print(f"You are currently in the {current_room}.")
            command = input("Enter your command: ").strip().lower()
        else:
            print(f"You cannot go that way.")
            command = input("Enter your command: ").strip().lower()
    elif command == "quit":
        print("Thank you for playing. Goodbye!")
        break
    else:
        print("Invalid command. Try again.")
        command = input("Enter your command: ").strip().lower()