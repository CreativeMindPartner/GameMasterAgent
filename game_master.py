# Game Master Agent
def game_suggestion(genre):
    if genre.lower() == "action":
        return "Try Call of Duty or Assassin's Creed for fast-paced action!"
    elif genre.lower() == "puzzle":
        return "Play Portal 2 or The Witness for challenging puzzles!"
    else:
        return "Explore different genres to find your favorite game!"

# Test the function
user_input = input("Enter your preferred game genre (e.g., action, puzzle): ")
print(game_suggestion(user_input))