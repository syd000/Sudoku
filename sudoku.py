import pygame
import sys
from sudoku_generator import generate_sudoku
from Cell_Board import Board

pygame.init()

# Screen dimensions
width, height = 540, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Sudoku')

# Fonts
font = pygame.font.SysFont('Arial', 50, True)
smaller_font = pygame.font.SysFont('Arial', 40, True)
button_font = pygame.font.SysFont('Comic Sans', 20, True)

# Button rectangles
button_rects = {
    "Easy": pygame.Rect(50, 400, 100, 50),
    "Medium": pygame.Rect(220, 400, 100, 50),
    "Hard": pygame.Rect(380, 400, 100, 50),
}

# Load image
image = pygame.image.load('sudoku.jpg')

# Draw text utility function
def draw_text(text, font, color, surface, x, y):
    textobj = font.render(text, True, color)
    textrect = textobj.get_rect()
    textrect.center = (x, y)
    surface.blit(textobj, textrect)


# Display menu
def display_menu():
    # Draw the background image
    screen.blit(image, (0, 0))

    # Draw the text and buttons
    draw_text("Welcome to Sudoku!", font, 'black', screen, width // 2, 150)
    draw_text("Select Game Mode:", smaller_font, 'black', screen, width // 2, height // 2)

    for key in button_rects:
        # Outer blue border
        pygame.draw.rect(screen, "blue", button_rects[key].inflate(18, 18))  # Inflate adds size to the border

        # Inner white border
        pygame.draw.rect(screen, "white", button_rects[key].inflate(10, 10))

        # Button fill
        pygame.draw.rect(screen, (46, 56, 143), button_rects[key])

    # Draw text in the middle of each button
    draw_text("EASY", button_font, 'black', screen, button_rects["Easy"].centerx, button_rects["Easy"].centery)
    draw_text("MEDIUM", button_font, 'black', screen, button_rects["Medium"].centerx, button_rects["Medium"].centery)
    draw_text("HARD", button_font, 'black', screen, button_rects["Hard"].centerx, button_rects["Hard"].centery)

    pygame.display.flip()


# Displays winning screen
def winning_screen():
    # Draw the background image
    screen.blit(image, (0, 0))

    button_width, button_height = 150, 50
    button_rect = pygame.Rect((width // 2 - button_width // 2, height // 2 + 100, button_width, button_height))

    draw_text("Game Won!", font, 'black', screen, width // 2, 200)

    # Draws the button
    pygame.draw.rect(screen, "blue", button_rect.inflate(18, 18))
    pygame.draw.rect(screen, "white", button_rect.inflate(11, 11))
    pygame.draw.rect(screen, (46, 56, 143), button_rect)

    # Draw text
    draw_text("EXIT", button_font, 'white', screen, button_rect.centerx, button_rect.centery)

    # Update the display
    pygame.display.flip()

    return button_rect


# Displays losing screen
def losing_screen():
    # Draw the background image
    screen.blit(image, (0, 0))

    button_width, button_height = 150, 50
    button_rect = pygame.Rect((width // 2 - button_width // 2, height // 2 + 100, button_width, button_height))

    draw_text("Game Over :(", font, 'black', screen, width // 2, 200)

    # Draws the button
    pygame.draw.rect(screen, "blue", button_rect.inflate(18, 18))
    pygame.draw.rect(screen, "white", button_rect.inflate(11, 11))
    pygame.draw.rect(screen, (46, 56, 143), button_rect)

    # Draw text
    draw_text("RESTART", button_font, 'white', screen, button_rect.centerx, button_rect.centery)

    # Update the display
    pygame.display.flip()

    return button_rect

# Main game loop
def main():
    running = True
    game_started = False

    while running:
        # Display the menu if the game hasn't started
        if not game_started:
            display_menu()  # Show the menu

        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # Handle mouse click for difficulty selection
            if event.type == pygame.MOUSEBUTTONDOWN and not game_started:
                if button_rects["Easy"].collidepoint(event.pos):
                    print("Easy")
                    game_started = True
                    puzzle_data = generate_sudoku(9, 30)
                    board = Board(width, height, screen, puzzle_data)

                elif button_rects["Medium"].collidepoint(event.pos):
                    print("Medium")
                    game_started = True
                    puzzle_data = generate_sudoku(9, 40)
                    board = Board(width, height, screen, puzzle_data)

                elif button_rects["Hard"].collidepoint(event.pos):
                    print("Hard")
                    game_started = True
                    puzzle_data = generate_sudoku(9, 50)
                    board = Board(width, height, screen, puzzle_data)

            # Handle in-game events if the game has started
            while game_started:
                # Background color for screen
                screen.fill((255, 248, 214))

                # Draw the board
                board.draw()
                reset = pygame.draw.rect(screen, (0, 0, 255), (width // 3 - 100, height - 55, 100, 50),
                                         3)  # reset button
                restart = pygame.draw.rect(screen, (0, 0, 255), (width // 3 + 30, height - 55, 120, 50),
                                           3)  # restart button
                exit = pygame.draw.rect(screen, (0, 0, 255), (width // 3 + 180, height - 55, 100, 50), 3)  # exit button

                # Draws reset, restart, and exit buttons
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
                    if board.check_board():  # Win condition
                        win_button = winning_screen()
                        if event.type == pygame.MOUSEBUTTONDOWN:
                            if win_button.collidepoint(event.pos):
                                game_started = False
                                running = False
                    else:  # Lose condition
                        lose_button = losing_screen()
                        if event.type == pygame.MOUSEBUTTONDOWN:
                            if lose_button.collidepoint(event.pos):
                                game_started = False
                                display_menu()

                # Handle events
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        game_started = False
                        running = False
                    elif event.type == pygame.MOUSEBUTTONDOWN:
                        if reset.collidepoint(event.pos):  # Resets sudoku board
                            board.reset_to_original()
                            print("Reset Board")
                        elif restart.collidepoint(event.pos):  # This button returns player to main menu
                            game_started = False
                            board = None
                        elif exit.collidepoint(event.pos):  # Exits game
                            game_started = False
                            running = False
                            print("Exited game")
                        # Get the mouse position and convert to row/column
                        else:
                            x, y = event.pos
                            row = y // 60
                            col = x // 60
                            if y > 540: # Prevents} game from crashing if mouse position is outside board
                                continue
                            else:
                                board.select(row, col)

                    # Number and arrow inputs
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
                                if row == 8: # If selected cell is on bottom row, down arrow selects top row
                                    row = -1
                                board.select(row + 1, col)
                            elif event.key == pygame.K_LEFT:
                                board.select(row, col - 1)
                            elif event.key == pygame.K_RIGHT:
                                if col == 8: # If selected cell is on rightmost col, right arrow selects leftmost col
                                    col = -1
                                board.select(row, col + 1)
                        else:
                            if event.key == pygame.K_UP or event.key == pygame.K_DOWN or event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                                board.select(0, 0)

                # Update the screen
                pygame.display.update()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()