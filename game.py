import pygame

from flower import Flower
from customer import Customer
from utils import save_score, load_score


class Game:

    def __init__(self):

        pygame.init()

        self.screen = pygame.display.set_mode((1000, 700))

        pygame.display.set_caption("Flower Shop")

        self.clock = pygame.time.Clock()

        self.font = pygame.font.SysFont(None, 40)

        self.running = True

        self.score = 0

        self.highscore = load_score()

        self.customer = Customer()

        self.flowers = [

            Flower(
                "Rose",
                "assets/flowers/rose.png",
                150,
                500,
                10
            ),

            Flower(
                "Tulip",
                "assets/flowers/tulip.png",
                400,
                500,
                15
            ),

            Flower(
                "Lily",
                "assets/flowers/lily.png",
                650,
                500,
                20
            )

        ]

    def check_order(self, flower):

        if flower.name == self.customer.current_order:

            self.score += flower.price

            self.customer.new_order()

        else:

            self.score -= 5

    def draw(self):

        self.screen.fill((255, 220, 230))

        order_text = self.font.render(
            f"Customer wants: {self.customer.current_order}",
            True,
            (0, 0, 0)
        )

        self.screen.blit(order_text, (50, 50))

        score_text = self.font.render(
            f"Money: {self.score}",
            True,
            (0, 0, 0)
        )

        self.screen.blit(score_text, (50, 100))

        high_text = self.font.render(
            f"Highscore: {self.highscore}",
            True,
            (0, 0, 0)
        )

        self.screen.blit(high_text, (50, 150))

        for flower in self.flowers:

            flower.draw(self.screen)

        pygame.display.update()

    def run(self):

        while self.running:

            for event in pygame.event.get():

                if event.type == pygame.QUIT:

                    save_score(
                        max(self.score, self.highscore)
                    )

                    self.running = False

                if event.type == pygame.MOUSEBUTTONDOWN:

                    pos = pygame.mouse.get_pos()

                    for flower in self.flowers:

                        if flower.is_clicked(pos):

                            self.check_order(flower)

            self.draw()

            self.clock.tick(60)

        pygame.quit()