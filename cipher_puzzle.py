from escape_puzzle import EscapePuzzle


class CipherPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Cipher Terminal", "PISAY")

    def display_puzzle(self):
        print("===== CIPHER TERMINAL =====")
        print("Decode the encrypted message:")
        print("QJTBZ")
        print("Hint: Move each letter one position backward in the alphabet.")

    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out():
            return False

        ans = str(user_answer).strip().upper()
        if self.is_correct(ans):
            self.mark_solved()
            return True

        self.record_attempt()
        return False
