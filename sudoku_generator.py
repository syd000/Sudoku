# import math
import random

"""
This was adapted from a GeeksforGeeks article "Program for Sudoku Generator" by Aarti_Rathi and Ankur Trisal
https://www.geeksforgeeks.org/program-sudoku-generator/

"""


class SudokuGenerator:

    # initialize class variables and set up the 2D board, Return: None
    def __init__(self, row_length, removed_cells):
        self.row_length = row_length  # the length of each row, should be 9
        self.removed_cells = removed_cells  # the total number of cells to be removed, int
        self.board = []  # a 2D list of ints to represent the board
        for i in range(self.row_length):
            self.board.append([0] * self.row_length)
        self.box_length = 3  # math.sqrt(self.row_length)  # the square root of row_length, should be 3

    # Returns a 2D python list of numbers which represents the board
    def get_board(self):
        return self.board

    # Displays the board to the console, Return: None
    def print_board(self):
        for row in self.board:
            print(*row)

    '''
    Determines if num is contained in the specified row (horizontal) of the board
    If num is already in the specified row, return False. Otherwise, return True
    
    Parameters:
    row is the index of the row we are checking
    num is the value we are looking for in the row
    
    Return: boolean
    '''

    def valid_in_row(self, row, num):
        if num in self.board[row - 1]:
            return False
        else:
            return True

    '''
    Determines if num is contained in the specified column (vertical) of the board
    If num is already in the specified col, return False. Otherwise, return True
    
    Parameters:
    col is the index of the column we are checking
    num is the value we are looking for in the column
    
    Return: boolean
    '''

    def valid_in_col(self, col, num):
        for row in self.board:
            if num == row[col - 1]:
                return False
        return True

    '''
    Determines if num is contained in the 3x3 box specified on the board
    If num is in the specified box starting at (row_start, col_start), return False.
    Otherwise, return True
    
    Parameters:
    row_start and col_start are the starting indices of the box to check
    i.e. the box is from (row_start, col_start) to (row_start+2, col_start+2)
    num is the value we are looking for in the box
    
    Return: boolean
    '''

    def valid_in_box(self, row_start, col_start, num):
        for i in range(row_start, row_start + 3):
            for j in range(col_start, col_start + 3):
                if num == self.board[(i - 1)][(j - 1)]:
                    return False
        return True

    '''
    Determines if it is valid to enter num at (row, col) in the board
    This is done by checking that num is unused in the appropriate, row, column, and box
    
    Parameters:
    row and col are the row index and col index of the cell to check in the board
    num is the value to test if it is safe to enter in this cell
    
    Return: boolean
    '''

    def is_valid(self, row, col, num):
        # testing until we have full board
        start_row = 0
        start_col = 0
        if 1 <= row <= 3:
            start_row = 1
        elif 4 <= row <= 6:
            start_row = 4
        elif 7 <= row <= 9:
            start_row = 7
        if 1 <= col <= 3:
            start_col = 1
        elif 4 <= col <= 6:
            start_col = 4
        elif 7 <= col <= 9:
            start_col = 7
        if self.valid_in_row(row, num) and self.valid_in_col(col, num) and self.valid_in_box(start_row, start_col, num):
            return True
        else:
            return False

    '''
    Fills the specified 3x3 box with values
    For each position, generates a random digit which has not yet been used in the box
    
    Parameters:
    row_start and col_start are the starting indices of the box to check
    i.e. the box is from (row_start, col_start) to (row_start+2, col_start+2)
    
    Return: None
    '''

    def fill_box(self, row_start, col_start):
        temp = []
        for i in range(row_start, row_start + 3):
            for j in range(col_start, col_start + 3):
                while True:
                    num = random.randrange(1, 10)
                    if num not in temp:
                        self.board[i - 1][j - 1] = num
                        temp.append(num)
                        break

    '''
    Fills the three boxes along the main diagonal of the board
    These are the boxes which start at (0,0), (3,3), and (6,6)
    
    Parameters: None
    Return: None
    '''

    def fill_diagonal(self):
        self.fill_box(1, 1)
        self.fill_box(4, 4)
        self.fill_box(7, 7)

    '''
    DO NOT CHANGE
    Provided for students
    Fills the remaining cells of the board
    Should be called after the diagonal boxes have been filled
    
    Parameters:
    row, col specify the coordinates of the first empty (0) cell
    
    Return:
    boolean (whether or not we could solve the board)
    '''
    '''
    def fill_remaining(self, row, col):
        if col >= self.row_length and row < self.row_length - 1:
            row += 1
            col = 0
        if row >= self.row_length and col >= self.row_length:
            return True
        if row < self.box_length:
            if col < self.box_length:
                col = self.box_length
        elif row < self.row_length - self.box_length:
            if col == int(row // self.box_length * self.box_length):
                col += self.box_length
        else:
            if col == self.row_length - self.box_length:
                row += 1
                col = 0
                if row >= self.row_length:
                    return True

        for num in range(1, self.row_length + 1):
            if self.is_valid(row, col, num):
                self.board[row][col] = num
                if self.fill_remaining(row, col + 1):
                    return True
                self.board[row][col] = 0
        return False
    '''

    def fill_remaining(self, row, col):
        # If we've gone past the last column, move to the next row
        if col >= self.row_length:
            col = 0
            row += 1
        # If we've filled all rows, we're done
        if row >= self.row_length:
            return True

        # Skip already filled cells (cells that are 0 are empty)
        if self.board[row][col] != 0:
            return self.fill_remaining(row, col + 1)

        # Try placing a valid number in the current cell
        for num in range(1, self.row_length + 1):
            if self.is_valid(row + 1, col + 1, num):  # row and col are 1-indexed for is_valid
                self.board[row][col] = num
                # Recursively attempt to fill the rest of the board
                if self.fill_remaining(row, col + 1):
                    return True
                # Backtrack if no solution was found
                self.board[row][col] = 0

        # If no valid number can be placed, return False
        return False

    '''
    DO NOT CHANGE
    Provided for students
    Constructs a solution by calling fill_diagonal and fill_remaining
    
    Parameters: None
    Return: None
    '''

    def fill_values(self):
        self.fill_diagonal()
        self.fill_remaining(0, self.box_length)

    '''
    Removes the appropriate number of cells from the board
    This is done by setting some values to 0
    Should be called after the entire solution has been constructed
    i.e. after fill_values has been called
    
    NOTE: Be careful not to 'remove' the same cell multiple times
    i.e. if a cell is already 0, it cannot be removed again
    
    Parameters: None
    Return: None
    '''

    def remove_cells(self):
        """
        for i in range(self.removed_cells):
            x = random.randrange(0, 9)
            y = random.randrange(0, 9)
            if self.board[x][y] == 0:
                i -= 1
                continue
            else:
                self.board[x][y] = 0
        """
        removed_count = 0  # Counter for removed cells
        while removed_count < self.removed_cells:
            x = random.randrange(0, 9)
            y = random.randrange(0, 9)
            if self.board[x][y] != 0:  # Only remove if it's not already 0
                self.board[x][y] = 0
                removed_count += 1  # Increment the removed cell counter


# This class represents a single cell in the Sudoku board. There are 81 Cells in a Board.
class Cell:
    def __init__(self, value, row, col, screen):
        self.value = value
        self.row = row
        self.col = col
        self.screen = screen

    def set_cell_value(self, value):
        return self.value

    def set_sketched_value(self, value):
        return self.value

    # Draws this cell, along with the value inside it.
    # If this cell has a nonzero value, that value is displayed.
    # Otherwise, no value is displayed in the cell.
    # The cell is outlined red if it is currently selected.
    def draw(self):
        pass


# This class represents an entire Sudoku board. A Board object has 81 Cell objects.
class Board:
    def __init__(self, width, height, screen, difficulty):
        # Constructor for the Board class.
        # screen is a window from PyGame.
        # difficulty is a variable to indicate if the user chose easy medium, or hard.
        pass

    def draw(self):
        # Draws an outline of the Sudoku grid, with bold lines to delineate the 3x3 boxes.
        # Draws every cell on this board.
        pass

    def select(self, row, col):
        # Marks the cell at (row, col) in the board as the current selected cell.
        # Once a cell has been selected, the user can edit its value or sketched value.
        pass

    def click(self, row, col):
        # If a tuple of (x,y) coordinates is within the displayed board
        # function returns a tuple of the (row, col) of the cell which was clicked.
        # Otherwise, this function returns None.
        pass

    def clear(self):
        # Clears the value cell.
        # Note that the user can only remove the cell values and sketched values that are filled by themselves.
        pass

    def sketch(self, value):
        # Sets the sketched value of the current selected cell equal to the user entered value.
        # It will be displayed at the top left corner of the cell using the draw() function.
        pass

    def place_number(self, value):
        # Sets the value of the current selected cell equal to the user entered value.
        # Called when the user presses the Enter key.
        pass

    def reset_to_original(self):
        # Resets all cells in the board to their original values (0 if cleared, otherwise the corresponding digit).
        pass

    def is_full(self):
        # Returns a Boolean value indicating whether the board is full or not.
        pass

    def update_board(self):
        # Updates the underlying 2D board with the values in all cells.
        pass

    def find_empty(self):
        # Finds an empty cell and returns its row and col as a tuple (x,y).
        pass

    def check_board(self):
        # Check whether the Sudoku board is solved correctly.
        pass


'''
DO NOT CHANGE
Provided for students
Given a number of rows and number of cells to remove, this function:
1. creates a SudokuGenerator
2. fills its values and saves this as the solved state
3. removes the appropriate number of cells
4. returns the representative 2D Python Lists of the board and solution

Parameters:
size is the number of rows/columns of the board (9 for this project)
removed is the number of cells to clear (set to 0)

Return: list[list] (a 2D Python list to represent the board)
'''


def generate_sudoku(size, removed):
    sudoku = SudokuGenerator(size, removed)
    sudoku.fill_values()
    board = sudoku.get_board()
    sudoku.remove_cells()
    board = sudoku.get_board()
    # sudoku.print_board()
    return board

# board = SudokuGenerator(9, 0)
# board.print_board()
# print(board.valid_in_row(2, 4))
# print(board.valid_in_col(2,7))
# print(board.valid_in_box(4,1,1))
# print(board.is_valid(2,1,5))

# generate_sudoku(9, 10)