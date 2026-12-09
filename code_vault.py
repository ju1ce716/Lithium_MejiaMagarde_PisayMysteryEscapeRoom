from escape_puzzle import EscapePuzzle

class CodeVault(EscapePuzzle):
    def __init__(self):
            super().__init__("Final Security Lock", 5152)
    def display_puzzle(self):
        print("===== FINAL SECURITY LOCK =====")
        print(f"\nCombine the following clues:\n\n1.Number of letters in the decoded message from Puzzle 1.\n2. The original security code from Puzzle 2. \n3. The number of puzzles before this vault.\n\nEnter the final four-digit code.")

    def check_answer(self, user_answer):
            if self.get_status() or self.is_locked_out():
                return False
    
            ans = str(user_answer).strip().upper()
            if self.is_correct(ans):
                self.mark_solved()
                return True
    
            self.record_attempt()
            return False
            
