##Amanjot Banga
##This program is an AI powered tic tac toe game
##June 10, 2024

##import libraries
import copy
import random
import sys

import numpy as np
import pygame

from constants import *  # Assuming constants.py defines all the required constants

# Initializing Pygame setup
pygame.init()
display_screen = pygame.display.set_mode((width, height)) ##display screen
pygame.display.set_caption("AI Tic Tac Toe") ##setting the caption
# The color setup
display_screen.fill(background_colour)

# The lines for the tic tac toe board but in matrix format
class Board: ##class for the board
    def __init__(self):
        self.squares = np.zeros((rows, columns))  # Accessing our numpy models
        self.empty_sqrs = self.squares  # [squares]
        self.marked_sqrs = 0  # each time we mark a square, we add 1 to this variable

    def final_state(self): ##function to check if the game is over
        '''
            @return 0 if there is no win yet
            @return 1 if player 1 wins
            @return 2 if player 2 wins
        '''
        # vertical wins
        for column in range(columns):
            if self.squares[0][column] == self.squares[1][column] == self.squares[2][column] != 0:
                return self.squares[0][column]

        # horizontal wins
        for row in range(rows):
            if self.squares[row][0] == self.squares[row][1] == self.squares[row][2] != 0:
                return self.squares[row][0]

        # descending diagonal
        if self.squares[0][0] == self.squares[1][1] == self.squares[2][2] != 0:
            return self.squares[1][1]

        # ascending diagonal
        if self.squares[2][0] == self.squares[1][1] == self.squares[0][2] != 0:
            return self.squares[1][1]

        return 0  # when no wins yet

    def mark_sqr(self, row, column, player): ##function to mark a square
        self.squares[row][column] = player
        self.marked_sqrs += 1

    def empty_square(self, row, column): ##function to check if a square is empty
        return self.squares[row][column] == 0 ##if it is zero, it is empty

    def get_empty_sqrs(self): ##function to get the empty squares
        empty_sqrs = []
        for row in range(rows): 
            for column in range(columns):
                if self.empty_square(row, column): 
                    empty_sqrs.append((row, column)) ##append the empty squares to the list

        return empty_sqrs ##return the list of empty squares

    def is_full(self): ##function to check if the board is full
        return self.marked_sqrs == 9 ##there are 9 dividend squares

    def is_empty(self): ##function to check if the board is empty
        return self.marked_sqrs == 0

# The class for the AI
class AI:
    def __init__(self, level=1, player=2): ##initializing the AI
        self.level = level 
        self.player = player

    def rnd(self, board): ##function to make a random move
        empty_squares = board.get_empty_sqrs()
        idx = random.randrange(0, len(empty_squares)) ##randomly select an empty square
        return empty_squares[idx]  #(row,column)

    def minimax(self, board, maximizing): ##function to make the AI move

        # terminal case
        case = board.final_state()

        # player 1 wins
        if case == 1:
            return 1, None # eval, move

        # player 2 wins
        if case == 2:
            return -1, None

        # draw
        elif board.is_full():
            return 0, None

        if maximizing: ##if it is the AI's turn
            max_eval = -100
            best_move = None
            empty_sqrs = board.get_empty_sqrs()

            ##the whole for loop means that it will go through all the empty squares and check if they are empty
            for (row, col) in empty_sqrs: 
                temp_board = copy.deepcopy(board)
                temp_board.mark_sqr(row, col, 1)
                eval = self.minimax(temp_board, False)[0]
                ##if the evaluation is greater than the max_eval
                if eval > max_eval: 
                    max_eval = eval
                    best_move = (row, col)

            return max_eval, best_move

        elif not maximizing: ##if it is the player's turn
            min_eval = 100
            best_move = None
            empty_sqrs = board.get_empty_sqrs()

            for (row, col) in empty_sqrs:
                temp_board = copy.deepcopy(board)
                temp_board.mark_sqr(row, col, self.player)
                eval = self.minimax(temp_board, True)[0]
                if eval < min_eval:
                    min_eval = eval
                    best_move = (row, col)

            return min_eval, best_move

    def eval(self, main_board): ##function to evaluate the board
        if self.level == 0:
            # random choice
            eval = 'random'
            move = self.rnd(main_board)
        else:
            # minimax algorithm choice
            eval, move = self.minimax(main_board, False)

        print(f'AI has chosen to mark the square in pos {move} with an eval of: {eval}') 
        ##function to be printed in the Console/Terminal

        return move  # (row,column)

# Tic-tac-toe square lines
class TTT_game: ##class for the game
    def __init__(self): ##initializing the game
        self.board = Board()
        self.player = 1  # Player 1 starts first
        self.ai = AI()
        self.gamemode = 'ai'  # pvp or ai
        self.running = True  # if the game is running, if player wins, or if draw
        self.show_lines()

    def show_lines(self): ##function to show the lines
        # Background
        display_screen.fill(background_colour)

        # Vertical lines
        pygame.draw.line(display_screen, line_colour, (width // 3, 0), (width // 3, height), line_width)
        pygame.draw.line(display_screen, line_colour, (2 * width // 3, 0), (2 * width // 3, height), line_width)

        # Horizontal lines
        pygame.draw.line(display_screen, line_colour, (0, height // 3), (width, height // 3), line_width)
        pygame.draw.line(display_screen, line_colour, (0, 2 * height // 3), (width, 2 * height // 3), line_width)

    def draw_figure(self, row, column): ##function to draw the figures, circle and cross
        if self.player == 1:
            # Draw cross (x)
            # Descending line
            start_desc = (column * square_size + offset, row * square_size + offset)
            end_desc = ((column + 1) * square_size - offset, (row + 1) * square_size - offset)
            pygame.draw.line(display_screen, cross_colour, start_desc, end_desc, cross_width)
            # Ascending line
            start_asc = (column * square_size + offset, (row + 1) * square_size - offset)
            end_asc = ((column + 1) * square_size - offset, row * square_size + offset)
            pygame.draw.line(display_screen, cross_colour, start_asc, end_asc, cross_width)

        elif self.player == 2:
            # Draw circle (o)
            center = (column * square_size + square_size // 2, row * square_size + square_size // 2)
            pygame.draw.circle(display_screen, circle_colour, center, radius, circle_width)

    def make_move(self, row, column): ##function to make a move
        self.board.mark_sqr(row, column, self.player)
        self.draw_figure(row, column)
        # pygame.display.update()  # Update the display after marking and drawing the figure
        self.next_turn()

    def next_turn(self): ##function to switch turns
        self.player = self.player % 2 + 1

    def change_gamemode(self): ##function to change the gamemode from ai to person vs person
        self.gamemode = 'ai' if self.gamemode == 'pvp' else 'pvp'

    def isover(self): ##function to check if the game is over
        return self.board.final_state() != 0 or self.board.is_full()

    def reset(self): ##function to reset the game
        self.__init__()

def main(): ##main function
    game = TTT_game()
    board = game.board
    ai = game.ai

    while True: ##while loop to keep the game running
        for event in pygame.event.get(): ##for loop to get the events
            if event.type == pygame.QUIT: ##if the user clicks the X button, then game finish
                pygame.quit()
                sys.exit()

            ##if the user clicks the mouse
            if event.type == pygame.KEYDOWN:
                # g-gamemode
                if event.key == pygame.K_g:
                    game.change_gamemode()

                # r-restart
                if event.key == pygame.K_r:
                    game.reset()

                # 0-random ai
                if event.key == pygame.K_0:
                    game.ai.level = 0

                # 1 - randome ai
                if event.key == pygame.K_1:
                    game.ai.level = 1

            ##if the user clicks the mouse
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = event.pos
                row = pos[1] // square_size
                column = pos[0] // square_size

                ##if the gamemode is ai
                if game.board.empty_square(row, column) and game.running:
                    game.make_move(row, column)

                    ##if the gamemode is ai and over
                    if game.isover():
                        game.running = False  # Want to know if game is finished

        ##if the gamemode is ai and not over
        if game.gamemode == 'ai' and game.player == game.ai.player and game.running:
            row, col = game.ai.eval(game.board)
            game.make_move(row, col)

            ##if the gamemode is ai and over again
            if game.isover():
                game.running = False

        pygame.display.update() ##update the display

main() ##calling the main function

