from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault


cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()
escape_puzzles = [cipher_terminal, logic_console, final_vault]


def run_puzzle(puzzle):
    puzzle.display_puzzle()
    user_answer = input("Enter your answer: ")
    is_correct = puzzle.check_answer(user_answer)

    if is_correct:
        print("Correct! Puzzle solved.")
    else:
        attempts = puzzle.get_attempts()
        remaining_attempts = max(0, 3 - attempts)
        print("Incorrect answer.")
        print(f"Incorrect attempts: {attempts}")
        print(f"Attempts remaining: {remaining_attempts}")
        if puzzle.is_locked_out():
            print("SECURITY WARNING: Maximum incorrect attempts reached.")

    return is_correct


def get_current_puzzle():
    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle
    return None


def view_progress():
    print("===== PUZZLE PROGRESS =====")
    next_puzzle_available = True

    for number, puzzle in enumerate(escape_puzzles, start=1):
        if puzzle.get_status():
            status = "SOLVED"
        elif not next_puzzle_available:
            status = "LOCKED"
        elif puzzle.is_locked_out():
            status = "SECURITY LOCKED"
            next_puzzle_available = False
        else:
            status = "AVAILABLE"
            next_puzzle_available = False

        print(f"{number}. {puzzle.puzzle_name} - {status}")


def view_attempts():
    print("===== INCORRECT ATTEMPTS =====")
    total_attempts = 0

    for puzzle in escape_puzzles:
        attempts = puzzle.get_attempts()
        print(f"{puzzle.puzzle_name}: {attempts}")
        total_attempts += attempts

    print(f"\nTotal Incorrect Attempts: {total_attempts}")


def solve_current_puzzle():
    puzzle = get_current_puzzle()
    if puzzle is None:
        print("Congratulations! You solved every puzzle and escaped!")
        return

    if puzzle.is_locked_out():
        print(f"SECURITY WARNING: {puzzle.puzzle_name} is locked.")
        return

    if run_puzzle(puzzle):
        next_puzzle = get_current_puzzle()
        if next_puzzle is None:
            print("Congratulations! You solved every puzzle and escaped!")
        else:
            print(f"{next_puzzle.puzzle_name} is now available.")
