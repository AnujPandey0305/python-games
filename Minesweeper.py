# Minesweeper with Customizable Grid size and Number of Mines

import random 


class Minesweeper:

    def __init__(self, size = 9, mines = 10):

        if size <= 0 or not 0 <= mines < size**2:
            raise ValueError("Invalid board size or mine count.")

        self.first_move = True
        self.size = size
        self.mines = mines
        self.hidden_board = [["." for i in range(size)] for j in range(size)]      
        self.neighbours = [(0,1), (0,-1), (1,0), (-1,0), (1,1), (1,-1), (-1,1), (-1,-1)]        
        self.board = [["." for i in range(size)] for j in range(size)]
        self.remaining_squares = size**2 - mines

    def generate_board(self, safe_row, safe_column):

        plotted = 0

        while plotted < self.mines:
            row, column = random.randrange(self.size), random.randrange(self.size)

            if self.hidden_board[row][column] == "." and (row, column) != (safe_row, safe_column):
                self.hidden_board[row][column] = "X"
                plotted += 1
        
        for i in range(self.size):
            for j in range(self.size):
                if self.hidden_board[i][j] != "X":

                    neighbour_mines = 0

                    for a,b in self.neighbours:
                        if 0 <= i + a <= self.size - 1 and 0 <= j + b <= self.size - 1 and self.hidden_board[i+a][j+b] == "X":
                            neighbour_mines += 1
                    
                    self.hidden_board[i][j] = str(neighbour_mines)


    def display_board(self):

        for i in self.board:
            print("|".join(i))
    
    def get_move(self):

        while True:

            try: 

                row = int(input("Row: " ))
                column = int(input("Column: "))

                if 1 <= row <= self.size and 1 <= column <= self.size and self.board[row-1][column-1] == ".":
                    return row, column

                print("Invalid square, Please choose again.")
            
            except ValueError:
                print(f"Please enter Integers between 1-{self.size}.")
    
    def make_move(self, row, column):

        if self.first_move:
            self.generate_board(row-1, column-1)
            self.first_move = False

        if self.hidden_board[row-1][column-1] != "X":
            self.board[row-1][column-1] = self.hidden_board[row-1][column-1]
            self.remaining_squares -= 1

        if self.board[row-1][column-1] == "0":

            stack = [(row-1, column-1)]

            while stack:

                x, y = stack.pop()
                

                for a,b in self.neighbours:
                    if 0 <= x + a <= self.size - 1 and 0 <= y + b <= self.size - 1 and self.board[x+a][y+b] == ".":
                        self.board[x+a][y+b] = self.hidden_board[x+a][y+b]
                        self.remaining_squares -= 1

                        if self.board[x+a][y+b] == "0":
                            stack.append((x+a, y+b))

    
    def check_game_over(self, row = None, column = None):

        if row is None and column is None:
            return False
        
        if self.hidden_board[row-1][column-1] == "X":

            print("Sorry that was a bomb, You lose!")
            print("Here is the solution:")

            for i in self.hidden_board:
                print("|".join(i))
            
            return True      
        
        if self.remaining_squares == 0:
            print("Congrats, you won!")
            return True
        
        return False

    
    def play(self):

        self.display_board()
        game_over = False

        while not game_over:

            row, column = self.get_move()
            self.make_move(row, column)
            self.display_board()
            game_over = self.check_game_over(row, column)

if __name__ == "__main__":
    game = Minesweeper()
    game.play()
