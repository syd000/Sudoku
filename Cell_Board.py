# This class represents a single cell in the Sudoku board. There are 81 Cells in a Board.
import pygame
import sudoku_generator

pygame.init()
# Font
font = pygame.font.SysFont('Arial', 40, True)
sketch_font = pygame.font.SysFont('Arial', 30, True)
button_font = pygame.font.SysFont('Arial', 30, True)

class Cell:
    def __init__(self, value, row, col, screen):
        self.value = value
        self.sketched_value = 0
        self.row = row
        self.col = col
        self.screen = screen
        self.selected = False

    def is_clicked(self, pos):
        # Check if the cell is clicked based on the mouse position
        x, y = self.row * 60, self.col * 60  # Use the correct pixel positions
        return x <= pos[0] < x + 60 and y <= pos[1] < y + 60

    def set_cell_value(self, value):
        # Set the value of the cell
        self.value = value

    def set_sketched_value(self, value):
        self.sketched_value = value

    def draw(self):
        cell_size = 60
        x = self.col * cell_size
        y = self.row * cell_size
        # Draw the cell and its content
        '''
        # Draw the cell
        pygame.draw.rect(self.screen, 'green', (self.row, self.col, 60, 60))

        # Draw the value if present
        if self.value != 0:
            self.screen.blit(font.render(f"{self.value}", True, 'red'), (self.row * 60 + 15, self.col * 60 + 5))

        # Draw the sketched value if present
        if self.sketched_value != 0:
            self.screen.blit(font.render(f"{self.sketched_value}", True, 'gray'), (self.row * 60 + 15, self.col * 60 + 35))

        # Draw a red outline if selected
        if self.selected:
            pygame.draw.rect(self.screen, 'red', (self.row * 60, self.col * 60, 60, 60), 5)
        '''
        # Draw the cell's border
        pygame.draw.rect(self.screen, (255, 255, 255), (x, y, cell_size, cell_size))  # Fill with white
        pygame.draw.rect(self.screen, (0, 0, 0), (x, y, cell_size, cell_size), 1)  # Border with black

        # Draw the actual value (if the cell is not empty)
        if self.value != 0:
            value_text = font.render(str(self.value), True, (0, 0, 0))
            self.screen.blit(value_text, (x + 18, y + 8))  # Adjust position for centering

        # Draw the sketched value (if any)
        if self.sketched_value != 0:
            sketched_text = sketch_font.render(str(self.sketched_value), True, (169, 169, 169))  # Light gray for sketches
            self.screen.blit(sketched_text, (x + 5, y))  # Positioning for sketches in bottom-left

        # Highlight the selected cell
        if self.selected:
            pygame.draw.rect(self.screen, (255, 0, 0), (x, y, cell_size, cell_size), 2)  # Red outline

# # used for testing cell class
# def main():
#     # Initialize Pygame screen
#     screen = pygame.display.set_mode((800, 600))
#     pygame.display.set_caption("Selectable Cell Example")
#     clock = pygame.time.Clock()
#
#     # Create a single cell
#     cell = Cell(5, 400, 300, screen)
#
#     running = True
#     while running:
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 running = False
#             elif event.type == pygame.MOUSEBUTTONDOWN:
#                 # Toggle selection if the cell is clicked
#                 if cell.is_clicked(event.pos):
#                     cell.selected = not cell.selected
#                 else:
#                     cell.selected = False  # Deselect if clicking outside the cell
#
#         # Clear the screen
#         screen.fill((0, 0, 0))
#
#         # Draw the cell
#         cell.draw()
#
#         # Update the display
#         pygame.display.flip()
#
#         # Cap the frame rate
#         clock.tick(30)
#
#     pygame.quit()
#     sys.exit()
#
#
# if __name__ == '__main__':
#     main()

# This class represents an entire Sudoku board. A Board object has 81 Cell objects.
class Board:
    def __init__(self, width, height, screen, difficulty):
        # Constructor for the Board class.
        # screen is a window from PyGame.
        # difficulty is a variable to indicate if the user chose easy, medium, or hard.
        self.width = width
        self.height = height
        self.screen = screen
        self.difficulty = difficulty
        # self.cells = [[Cell(0, col * 60, row * 60, screen) for col in range(9)] for row in range(9)]
        self.cells = [[None for _ in range(9)] for _ in range(9)]  # 2D list to hold Cell objects
        for row in range(9):
            for col in range(9):
                self.cells[row][col] = Cell(difficulty[row][col], row, col, screen)

        self.selected_cell = None

    def draw(self):
        # Draws an outline of the Sudoku grid, with bold lines to delineate the 3x3 boxes.
        # Draws every cell on this board.
        for row in range(9):
            for col in range(9):
                self.cells[row][col].draw()

        for i in range(1, 9):
            if i % 3 == 0:
                pygame.draw.line(self.screen, (0, 0, 0), (i * 60, 0), (i * 60, 539), 3)
                pygame.draw.line(self.screen, (0, 0, 0), (0, i * 60), (self.width, i * 60), 3)

        pygame.draw.rect(self.screen, (0, 0, 0), (0, 0, self.width, 540), 4) # sudoku box

    def select(self, row, col):
        # Marks the cell at (row, col) in the board as the current selected cell.
        # Once a cell has been selected, the user can edit its value or sketched value.
        # if 0 <= row < 9 and 0 <= col < 9:
        #   self.selected_cell = (row, col)
        if self.selected_cell:
            prev_row, prev_col = self.selected_cell
            self.cells[prev_row][prev_col].selected = False
        self.selected_cell = (row, col)
        self.cells[row][col].selected = True

    def click(self, row, col):
        # If a tuple of (x,y) coordinates is within the displayed board
        # function returns a tuple of the (row, col) of the cell which was clicked.
        # Otherwise, this function returns None.
        '''
        if 0 <= row < 9 and 0 <= col < 9:
            return (row, col)
        else:
            return None
        '''
        # function not needed

    def clear(self):
        # Clears the value cell.
        # Note that the user can only remove the cell values and sketched values that are filled by themselves.
        if self.selected_cell:
            row, col = self.selected_cell

            cell = self.cells[row][col]

            if self.difficulty[row][col] == 0:
                cell.set_cell_value(0)
                cell.set_sketched_value(0)

    def sketch(self, value):
        # Sets the sketched value of the current selected cell equal to the user entered value.
        # It will be displayed at the top left corner of the cell using the draw() function.
        if self.selected_cell:
            row, col = self.selected_cell
            if self.difficulty[row][col] == 0:
                self.cells[row][col].set_sketched_value(value)

    def place_number(self, value):
        # Sets the value of the current selected cell equal to the user entered value.
        # Called when the user presses the Enter key.
        if self.selected_cell:
            row, col = self.selected_cell
            if self.cells[row][col].value == 0:
                self.cells[row][col].set_cell_value(value)
                # self.is_full()

    def reset_to_original(self):
        # Resets all cells in the board to their original values (0 if cleared, otherwise the corresponding digit).
        for row in range(9):
            for col in range(9):
                self.cells[row][col] = Cell(self.difficulty[row][col], row, col, self.screen)
        # for row in range(9):
        #     for col in range(9):
        #         self.cells[row][col].value = 0


    def is_full(self):
        # Returns a Boolean value indicating whether the board is full or not.
        for row in range(9):
            for col in range(9):
                if self.cells[row][col].value == 0:
                    return False
        return True

    def update_board(self):
        # Updates the underlying 2D board with the values in all cells.
        board = []
        for row in range(9):
            board.append([self.cells[row][col].value for col in range(9)])
        return board

    def find_empty(self):
        # Finds an empty cell and returns its row and col as a tuple (x,y).
        for row in range(9):
            for col in range(9):
                if self.cells[row][col].value == 0:
                    return row, col
        return None

    def check_board(self):
        # Check whether the Sudoku board is solved correctly.
        for row in range(9):
            row_values = [self.cells[row][col].value for col in range(9)]
            # Remove 0s (empty cells) and check for duplicates
            row_values = [v for v in row_values if v != 0]
            if len(row_values) != len(set(row_values)):  # Check for duplicates
                return False

        # Check each column for duplicates
        for col in range(9):
            col_values = [self.cells[row][col].value for row in range(9)]
            # Remove 0s (empty cells) and check for duplicates
            col_values = [v for v in col_values if v != 0]
            if len(col_values) != len(set(col_values)):  # Check for duplicates
                return False

        # Check each 3x3 subgrid for duplicates
        for box_row in range(0, 9, 3):  # Iterate over 3x3 boxes
            for box_col in range(0, 9, 3):
                box_values = [
                    self.cells[row][col].value
                    for row in range(box_row, box_row + 3)
                    for col in range(box_col, box_col + 3)
                ]
                # Remove 0s (empty cells) and check for duplicates
                box_values = [v for v in box_values if v != 0]
                if len(box_values) != len(set(box_values)):  # Check for duplicates
                    return False

        return True

        # if sudoku_generator.is_valid(self, row, col, num):
        #     print("True")
        # else:
        #     print("False")
'''
# Initialize Pygame
pygame.init()

# Set up the screen
WIDTH = 540
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sudoku")

# Generate the Sudoku puzzle (9x9 grid, 40 cells removed)
puzzle_data = sudoku_generator.generate_sudoku(9, 30)

# Create the Board object
board = Board(WIDTH, HEIGHT, screen, puzzle_data)


board.place_number(1)
# Main game loop
running = True
while running:

    screen.fill((255, 248, 214))  # Clear screen with white background

    # Draw the board
    board.draw()
    reset = pygame.draw.rect(screen, (0, 0, 255), (WIDTH // 3 - 100, HEIGHT - 55, 100, 50), 3)  # reset button
    restart = pygame.draw.rect(screen, (0, 0, 255), (WIDTH // 3 + 30, HEIGHT - 55, 120, 50), 3)  # restart button
    exit = pygame.draw.rect(screen, (0, 0, 255), (WIDTH // 3 + 180, HEIGHT - 55, 100, 50), 3)  # exit button

    reset_text = "Reset"
    reset_text_surface = button_font.render(reset_text, True, (0, 0, 0))
    reset_text_rect = reset_text_surface.get_rect(center=reset.center)
    screen.blit(reset_text_surface, reset_text_rect)  # Adjust position for centering

    restart_text = "Restart"
    restart_text_surface = button_font.render(restart_text, True, (0, 0, 0))
    restart_text_rect = restart_text_surface.get_rect(center=restart.center)
    screen.blit(restart_text_surface, restart_text_rect)

    exit_text = "Exit"
    exit_text_surface = button_font.render(exit_text, True, (0, 0, 0))
    exit_text_rect = exit_text_surface.get_rect(center=exit.center)
    screen.blit(exit_text_surface, exit_text_rect)

    if board.is_full():
        print("board is full")
        if board.check_board(): # this should go to the win screen
            print("board is correct")
            running = False
        else: # this should go to the lose screen
            print("board is incorrect")
            running = False
    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if reset.collidepoint(event.pos): # resets sudoku board
                board.reset_to_original()
                print("Reset Board")
            elif restart.collidepoint(event.pos): # this button returns player to main menu
                pass
            elif exit.collidepoint(event.pos): # exits game
                running = False
                print("Exited game")
            # Get the mouse position and convert to row/column
            else:
                x, y = event.pos
                row = y // 60
                col = x // 60
                board.select(row, col)

        if event.type == pygame.KEYDOWN:
            if board.selected_cell:
                row, col = board.selected_cell
                if event.key == pygame.K_1:
                    board.sketch(1)
                elif event.key == pygame.K_2:
                    board.sketch(2)
                elif event.key == pygame.K_3:
                    board.sketch(3)
                elif event.key == pygame.K_4:
                    board.sketch(4)
                elif event.key == pygame.K_5:
                    board.sketch(5)
                elif event.key == pygame.K_6:
                    board.sketch(6)
                elif event.key == pygame.K_7:
                    board.sketch(7)
                elif event.key == pygame.K_8:
                    board.sketch(8)
                elif event.key == pygame.K_9:
                    board.sketch(9)
                elif event.key == pygame.K_BACKSPACE or event.key == pygame.K_DELETE:
                    board.clear()
                elif event.key == pygame.K_RETURN:
                    board.place_number(board.cells[row][col].sketched_value)
                    board.sketch(0)
                elif event.key == pygame.K_UP:
                    board.select(row - 1, col)
                elif event.key == pygame.K_DOWN:
                    board.select(row + 1, col)
                elif event.key == pygame.K_LEFT:
                    board.select(row, col - 1)
                elif event.key == pygame.K_RIGHT:
                    board.select(row, col + 1)
            else:
                if event.key == pygame.K_UP or event.key == pygame.K_DOWN or event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                    board.select(0,0)




    # Update the screen
    pygame.display.update()

pygame.quit()
'''