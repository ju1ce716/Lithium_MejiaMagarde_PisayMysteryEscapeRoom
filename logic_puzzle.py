from escape_puzzle import EscapePuzzle


class LogicPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Logic Console", 15)

    def display_puzzle(self):
        print("===== LOGIC CONSOLE =====")
        print("A security code is multiplied by 3,")
        print("Then increased by 12.")
        print("The result is 57.")
        print("What is the original security code?")

    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out():
            return False

        ans = str(user_answer).strip().upper()
        if self.is_correct(ans):
            self.mark_solved()
            return True

        self.record_attempt()
        return False
