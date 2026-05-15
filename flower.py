import pygame


class Flower:

    def __init__(self, name, image_path, x, y, price):

        self.name = name

        self.price = price

        self.image = pygame.image.load(image_path)

        self.image = pygame.transform.scale(
            self.image,
            (100, 100)
        )

        self.rect = self.image.get_rect(
            topleft=(x, y)
        )

    def draw(self, screen):

        screen.blit(self.image, self.rect)

    def is_clicked(self, pos):

        return self.rect.collidepoint(pos)