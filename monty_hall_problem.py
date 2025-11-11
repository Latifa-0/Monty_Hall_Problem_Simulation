#--------------------------------
# monty_hall_problem.py
# Monty Hall Problem Simulation
# Createt on: 11.11.2025
# Author: Latifa Ali
#--------------------------------

import random

def get_user_choice():
    """Asks the user to choose a door (1, 2, or 3)."""
    while True:
        try:
            choice = int(input("Please choose a door (1, 2, or 3): "))
            if choice in [1, 2, 3]:
                return choice
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def host_opens_door(prize_door, initial_choice):
    """The host opens an empty door that is not the user's initial choice."""
    available_doors = [1, 2, 3]
    doors_to_exclude = [prize_door, initial_choice]
    
    eligible_to_open = [d for d in available_doors if d not in doors_to_exclude]
    
    # If the user chose the prize, the host can open either of the two empty doors.
    if len(eligible_to_open) == 2:
        return random.choice(eligible_to_open)
    # If the user chose an empty door, the host must open the one remaining empty door.
    elif len(eligible_to_open) == 1:
        return eligible_to_open[0]
    # This scenario handles the case where initial_choice == prize_door, and the host randomly opens one of the others.
    elif len(eligible_to_open) == 0:
        remaining_doors = [d for d in available_doors if d != initial_choice]
        return random.choice(remaining_doors)


def play_interactive_game():
    """Runs a single interactive round of the Monty Hall game for the user."""
    print("\n--- Monty Hall Game: Interactive Round ---")
    
    # 1. Setup: Prize behind a random door
    prize_door = random.randint(1, 3)
    
    # 2. User chooses a door
    initial_choice = get_user_choice()
    print(f"You chose door {initial_choice}.")
    
    # 3. Host opens an empty door
    opened_door = host_opens_door(prize_door, initial_choice)
    print(f"The host opens door {opened_door}, revealing that it has NO prize.")
    
    # 4. Identify the switch door
    available_doors = [1, 2, 3]
    switch_door = [d for d in available_doors if d not in [initial_choice, opened_door]][0]
    
    # 5. User decides to stay or switch
    while True:
        decision = input(f"Do you want to STICK with door {initial_choice} or SWITCH to door {switch_door}? (s/w): ").lower()
        if decision == 's':
            final_choice = initial_choice
            strategy = "Stay"
            break
        elif decision == 'w':
            final_choice = switch_door
            strategy = "Switch"
            break
        else:
            print("Invalid input. Please enter 's' for stay or 'w' for switch.")

    print(f"You chose to {strategy} and your final door is {final_choice}.")

    # 6. Reveal the result
    print(f"The prize was behind door {prize_door}!")
    if final_choice == prize_door:
        print("CONGRATULATIONS! You won 100 Million Francs! ")
    else:
        print("Too bad! You did not win this time. ")

def simulate_monty_hall(rounds=1000):
    """Runs the Monty Hall simulation for both 'stay' and 'switch' strategies."""
    stay_wins = 0
    switch_wins = 0

    for _ in range(rounds):
        # Setup: Prize and initial choice are random
        doors = [1, 2, 3]
        prize_door = random.choice(doors)
        initial_choice = random.choice(doors)

        # STAY Strategy: Win if the initial choice was correct (1/3 probability).
        if initial_choice == prize_door:
            stay_wins += 1

        # SWITCH Strategy: Win if the initial choice was incorrect (2/3 probability).
        # If the choice was wrong, the host MUST open the other empty door, leaving the prize.
        if initial_choice != prize_door:
            switch_wins += 1

    # Calculate percentages
    stay_win_percentage = (stay_wins / rounds) * 100
    switch_win_percentage = (switch_wins / rounds) * 100

    return stay_win_percentage, switch_win_percentage

if __name__ == "__main__":
    
    # Run the Interactive Game
    play_interactive_game()
    
    # Run the Simulation
    SIMULATION_ROUNDS = 10000 
    print(f"\n" + "="*50)
    print(f"--- Monty Hall Simulation ({SIMULATION_ROUNDS} Rounds) ---")
    
    stay_percent, switch_percent = simulate_monty_hall(SIMULATION_ROUNDS)
    
    print(f"Simulation Complete:")
    print(f"Probability of Winning when you **STICK** with the initial choice: **{stay_percent:.2f}%**")
    print(f"Probability of Winning when you **SWITCH** your choice: **{switch_percent:.2f}%**")
    print("="*50)