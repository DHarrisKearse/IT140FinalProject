# Dhandeaka Harris-Kearse
import os, time


# TODO: As a stretch goal, implement ASCII graphics if there's time

# GAME SETUP
def show_story():
    # sets mood and gives player story
    print("Haunted Mansion Text Adventure Game")
    time.sleep(0.5)
    print("You wake up in the Conjure House. You are in the Courtyard...")
    time.sleep(0.5)
    print("The Bête Noire’s presence lurks all around...")
    time.sleep(0.5)
    print("To your west, you hear otherworldly growls...")
    time.sleep(1.0)


def show_instructions():
    # print a main menu and the commands
    print("Collect all 6 conjure items to defeat the darkness.")
    time.sleep(0.5)
    print("Move commands: go South, go North, go East, go West")
    time.sleep(0.5)
    print("Add to Inventory: get 'item name'")
    time.sleep(1.0)



def main():
    def article(word):
        return "an" if word[0].lower() in "aeiou" else "a"  # to use the proper article when listing a room item
    def is_empty(lst):
        return "empty" if len(lst) == 0 else inventory # wanted to return empty rather than "[]" if the inventory is empty
    def show_status():
        print(f"You are currently in the {current_room}.")
        time.sleep(0.5)
        print(f"Your current inventory is {is_empty(inventory)}.")
        time.sleep(1.0)
    def show_room_item():
        room_item = rooms[current_room]["item"]
        if room_item is not None and room_item not in inventory:
            print(f"Something catches your eye - {article(room_item)} {room_item} lies here.")

    play_again = "yes"
    while play_again == "yes":
        show_story()
        show_instructions()
        current_room = "Courtyard"
        rooms = {
            "Courtyard": {"north": "Utility Room",
                          "south": "Dining Room",
                          "east": "Study",
                          "west": "Conservatory",
                          "item": None
            },
            "Utility Room": {"south": "Courtyard",
                             "east": "Servant's Quarters",
                             "item": "Holy Oil"
            },
            "Dining Room": {"north": "Courtyard",
                            "east": "Kitchen",
                            "item": "Obsidian Mirror"
            },
            "Kitchen": {"west": "Dining Room",
                        "item": "Salt"
            },
            "Servant's Quarters": {"west": "Utility Room",
                                   "item": "Mojo Bag"
            },
            "Study": {"north": "Music Room",
                      "west": "Courtyard",
                      "item": "Book Of Conjure"
            },
            "Music Room": {"south": "Study",
                           "item": "Voodoo Doll"
            },
            "Conservatory": {"east": "Study",
                             "item": None  # Bête Noire lives here, no item
            }
        }
        required_items = ["Mojo Bag", "Obsidian Mirror", "Holy Oil", "Voodoo Doll",
                      "Salt", "Book Of Conjure"
                      ]
        inventory = []

        game_over = False

        while not game_over:
            show_status()
            show_room_item()
            command = input("Enter your command: ").strip().lower()

            # MOVE BETWEEN ROOMS
            if command.startswith("go "):
                direction = command.split()[1]
                if direction in rooms[current_room]:
                    next_room = rooms[current_room][direction]
                    current_room = next_room
                    # TODO: Animate sprite movement between rooms
                else:
                    print("You cannot go that way.")
                    time.sleep(1.0)

            # GET ITEM
            elif command.startswith("get "):
                item_name = command[4:].strip().title()  # e.g. "salt" -> "Salt"
                room_item = rooms[current_room]["item"]

                if room_item is not None and item_name == room_item:
                    if item_name not in inventory:
                        print(f"You move toward the {item_name} and pick it up...")
                        time.sleep(0.6)
                        inventory.append(item_name)
                        print(f"{item_name} has been added to your inventory.")
                        # Remove item from room
                        rooms[current_room]["item"] = None
                    else:
                        print("You already have that item.")
                        time.sleep(1.0)
                else:
                    print("You can't get that here.")
                    time.sleep(1.0)

            # SHOW INVENTORY
            elif command == "inventory":
                print(f"Your inventory is {is_empty(inventory)}.")
                time.sleep(1.5)

            # QUIT
            elif command == "quit":
                print("You feel the shadows closing in as you leave the house...")
                game_over = True

            else:
                print("Invalid command.")
                time.sleep(1.0)

            # CHECK WIN CONDITION: all items + in Conservatory
            if not game_over and current_room == "Conservatory":
                if all(item in inventory for item in required_items):
                    # clear_screen()
                    # draw_world(current_room)
                    print("With all six conjure items, you perform the ritual!")
                    print("BÊTE NOIRE SHRIEKS AS IT IS BANISHED!")
                    print("You have saved the mansion.")
                    game_over = True
                    time.sleep(3.0)
                else:
                    print("You sense Bête Noire nearby, but you are not ready...")
                    print("Without all the conjure items, You failed to defeat The Beast!")
                    print("GAME OVER!")
                    game_over = True
                    time.sleep(3.0)

        # Ask to play again
        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again == "no":
            print("Thanks for playing. Goodbye!")
            break

if __name__ == "__main__":
    main()