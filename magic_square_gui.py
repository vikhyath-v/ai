import tkinter as tk
from itertools import combinations

# Magic square: sum any 3 in a line = 15
magic = {(0,0):8, (0,1):1, (0,2):6, 
         (1,0):3, (1,1):5, (1,2):7, 
         (2,0):4, (2,1):9, (2,2):2}

class MagicTicTacToe:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Magic Square Tic Tac Toe")
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.buttons = []
        self.game_over = False
        
        tk.Label(self.root, text="Get 3 numbers that sum to 15!").pack()
        
        # Create 3x3 grid
        frame = tk.Frame(self.root)
        frame.pack()
        for i in range(3):
            row = []
            for j in range(3):
                btn = tk.Button(frame, text='', width=4, height=2, font=('Arial', 20),
                               command=lambda r=i, c=j: self.play(r, c))
                btn.grid(row=i, column=j)
                row.append(btn)
            self.buttons.append(row)
        
        self.status = tk.Label(self.root, text="Your turn!")
        self.status.pack()
        
        tk.Button(self.root, text="Reset", command=self.reset).pack()
    
    def get_moves(self, player):
        return [magic[(i,j)] for i in range(3) for j in range(3) if self.board[i][j] == player]
    
    def check_win(self, player):
        moves = self.get_moves(player)
        return any(sum(combo) == 15 for combo in combinations(moves, 3))
    
    def ai_move(self):
        # Try to win or block
        for player in ['O', 'X']:
            moves = self.get_moves(player)
            for i, j in [(i,j) for i in range(3) for j in range(3) if self.board[i][j] == ' ']:
                for combo in combinations(moves, 2):
                    if sum(combo) + magic[(i,j)] == 15:
                        return i, j
        
        # Pick center, then corners, then sides
        for pos in [(1,1), (0,0), (0,2), (2,0), (2,2), (0,1), (1,0), (1,2), (2,1)]:
            if self.board[pos[0]][pos[1]] == ' ':
                return pos
    
    def play(self, row, col):
        if self.game_over or self.board[row][col] != ' ':
            return
        
        # Player move
        self.board[row][col] = 'X'
        self.buttons[row][col].config(text='X', state='disabled')
        
        if self.check_win('X'):
            self.status.config(text="You win!")
            self.game_over = True
            return
        
        if all(cell != ' ' for row in self.board for cell in row):
            self.status.config(text="Draw!")
            self.game_over = True
            return
        
        # AI move
        ai_pos = self.ai_move()
        if ai_pos:
            r, c = ai_pos
            self.board[r][c] = 'O'
            self.buttons[r][c].config(text='O', state='disabled')
            
            if self.check_win('O'):
                self.status.config(text="AI wins!")
                self.game_over = True
    
    def reset(self):
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.game_over = False
        for i in range(3):
            for j in range(3):
                self.buttons[i][j].config(text='', state='normal')
        self.status.config(text="Your turn!")
    
    def run(self):
        self.root.mainloop()

MagicTicTacToe().run()