# Initialize the game board as a list of 9 empty spaces.
# Each index (0–8) represents a cell in the 3x3 tic-tac-toe grid.
board_list = [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ']

# Print a visual guide showing the board and the corresponding index positions
# to help the user know which index to enter for each move.
print("""
    | | | |                         |0|1|2|
    | | | |  use this index >>>>>   |3|4|5|
    | | | |                         |6|7|8|
      """)

# The game starts with player X
user_turn = "X"


def check_winner():
    """
    Checks if there is a winning combination on the board.
    Returns 'X' or 'O' if a player wins, otherwise returns None.
    """

    # List of all 8 possible winning combinations using board indices.
    win_combinations = [
        [0, 1, 2],  # First row
        [3, 4, 5],  # Second row
        [6, 7, 8],  # Third row
        [0, 3, 6],  # First column
        [1, 4, 7],  # Second column
        [2, 5, 8],  # Third column
        [0, 4, 8],  # Main diagonal
        [2, 4, 6]   # Opposite diagonal
    ]

    # Loop through each possible winning combination
    for combo in win_combinations:
        a, b, c = combo  # Unpack the three indices
        # Check if all three positions are equal and not empty
        if board_list[a] == board_list[b] == board_list[c] and board_list[a] != ' ':
            return board_list[a]  # Return the winner symbol ('X' or 'O')

    # If no winning combination is found, return None
    return None


def play():
    """
    Main game loop that:
    - Takes turns between X and O
    - Prompts the user for input
    - Updates and displays the board
    - Checks for a winner after each move
    """
    global user_turn  # To modify the global variable user_turn inside the function

    # Loop through the board (max 9 moves in total)
    for n in board_list:
        # Check if any player has already won before the next turn
        winner = check_winner()
        if winner:
            print(f"User {winner} won!!")
            return  # End the game immediately when someone wins
        
        # Ask the current player to choose a board index (0–8)
        user_choice = int(input(f"user {user_turn}, enter index: "))
        
        # Validate the index
        if user_choice <= 9:
            index = user_choice

            # Check if the chosen cell is empty
            if board_list[index] == " ":
                # Place the player's symbol ('X' or 'O') in the chosen cell
                board_list[index] = user_turn
            else:
                # If the cell is already filled, the player loses
                print(f"User {user_turn} lost!")
                return
            
            # Print the updated game board after each move
            for i in range(0, 9, 3):
                print(f"|{board_list[i]}|{board_list[i+1]}|{board_list[i+2]}|")
            
        else: 
            # If the player enters an invalid index, show an error message
            print("who goes you!")  # (colloquial expression meaning "what are you doing?")
        
        # Switch turns between players after every valid move
        if user_turn == "X":
            user_turn = "O"
        else:
            user_turn = "X"

    return  # End of play function


# Start the game
play()
