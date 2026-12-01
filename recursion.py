def clean(rooms):
    if not rooms:
        print("All rooms clean")
        return
    print(f"Now cleaning {rooms[0]}")
    clean(rooms[1:])

# home_rooms = ["Bedroom", "Kitchen", "Living room", "Bathroom", "Dining room"]
# clean(home_rooms)