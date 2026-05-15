import pygame

class Button:

    def __init__(self, x, y, width, height, color, text):

        self.rect = pygame.Rect(x, y, width, height)

        self.color = color
        self.text = text

    def draw(self, screen, font):

        pygame.draw.rect(screen, self.color, self.rect)

        text_surface = font.render(self.text, True, (255, 255, 255))

        screen.blit(
            text_surface,
            (self.rect.x + 20, self.rect.y + 10)
        )

    def is_clicked(self, pos):

        return self.rect.collidepoint(pos)