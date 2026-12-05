"""
Experiment 1(b) - Week 1 : Vacuum Cleaner Agent
Student : Mayank Joshi
USN     : 1WA24CS168
Course  : Artificial Intelligence (23CS5PCAIN)

Aim
---
To implement a simple reflex vacuum cleaner agent for a two-room world
(Room A and Room B), each room being Clean or Dirty.

Algorithm
---------
1. Initialise Room A and Room B as Clean/Dirty and place the agent in A or B.
2. SENSE: read the status of the room the agent is in.
3. ACT:
   - if the room is Dirty -> SUCK (the room becomes Clean);
   - else if the agent is in A -> move RIGHT to B;
   - else the agent is in B -> move LEFT to A.
4. Repeat for a fixed number of steps and display the final room states.
"""

VALID_STATUS = ("Clean", "Dirty")


def sense(rooms, location):
    """Percept: the status of the current room."""
    return rooms[location]


def act(rooms, location, status):
    """Apply the reflex rule; return (new_location, action_description)."""
    if status == "Dirty":
        rooms[location] = "Clean"
        return location, f"Location {location}: Dirty -> Suck -> Clean"
    if location == "A":
        return "B", "Location A: Clean -> Move Right -> B"
    return "A", "Location B: Clean -> Move Left -> A"


def read_choice(prompt, options, default):
    """Read one of `options` (case-insensitive); blank input gives `default`."""
    while True:
        text = input(f"{prompt} [{default}]: ").strip().capitalize()
        if not text:
            return default
        if text in options:
            return text
        print(f"Please enter one of: {', '.join(options)}")


def run_agent(rooms, location, steps=6):
    """Run the sense-act loop for `steps` steps."""
    print("Initial:", rooms, "| Vacuum at", location)
    for _ in range(steps):
        status = sense(rooms, location)
        location, message = act(rooms, location, status)
        print(message)
    print("Final:", rooms)


def main():
    rooms = {
        "A": read_choice("Status of Room A (Clean/Dirty)", VALID_STATUS, "Dirty"),
        "B": read_choice("Status of Room B (Clean/Dirty)", VALID_STATUS, "Dirty"),
    }
    location = read_choice("Starting room (A/B)", ("A", "B"), "A")
    run_agent(rooms, location)
    print("\nName : Mayank Joshi")
    print("USN  : 1WA24CS168")


if __name__ == "__main__":
    main()
