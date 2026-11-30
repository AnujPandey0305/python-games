# WORDLE 

import random
from pathlib import Path

class Wordle:

    GREEN = "\033[42m"
    YELLOW = "\033[43m"
    GREY = "\033[100m"
    RESET = "\033[0m"

    def __init__(self):

        folder = Path(__file__).parent

        with open(folder / "answer_words.txt", "r") as file:
            self.answer_words = file.read().upper().split()

        with open(folder / "valid_words.txt", "r") as file:
            self.valid_words = set(file.read().upper().split())

        self.valid_words.update(self.answer_words)

        self.secret_word = random.choice(self.answer_words)
        self.board = [[" . " for i in range(5)] for j in range(6)]
        self.tries = 0
    
    def display_board(self):

        for i in self.board:
            print("|".join(i))
    
    def get_guess(self):

        while True:

            guess = input("What is your guess? ").strip().upper()

            if len(guess) != 5 or not guess.isalpha():
                print("Guess must be 5 letters. Try again...")
                    
            elif guess not in self.valid_words: 
                print("Not a valid English word. Try again...")
            
            else:
                return guess
    
    def make_move(self, guess):

        counts = {}
        visited = set()

        for char in self.secret_word:
            counts[char] = counts.get(char, 0) + 1

        for i in range(5):

            if guess[i] == self.secret_word[i]:
                self.board[self.tries][i] = (f"{self.GREEN} {guess[i]} {self.RESET}")
                counts[guess[i]] -= 1
                visited.add(i)
        
        for i in range(5):

            if i not in visited:

                if counts.get(guess[i], 0) > 0:
                    self.board[self.tries][i] = (f"{self.YELLOW} {guess[i]} {self.RESET}")
                    counts[guess[i]] -= 1
                else:
                    self.board[self.tries][i] = (f"{self.GREY} {guess[i]} {self.RESET}")
        
    def check_game_over(self, guess):

        if guess == self.secret_word:
            print("Congrats, you got the Secret Word!")
            return True
        
        if self.tries >= 6:
            print(f"Sorry you lost, The correct answer was {self.secret_word}!")
            return True
        
        return False
    
    def play(self):

        self.display_board()

        while True:

            guess = self.get_guess()
            self.make_move(guess)
            self.display_board()
            self.tries += 1

            if self.check_game_over(guess):
                break


if __name__ == "__main__":
    game = Wordle()
    game.play()




        
