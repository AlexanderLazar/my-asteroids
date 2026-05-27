import random

import pygame

import circleshape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(circleshape.CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            theta = random.uniform(20, 50)
            new_vel1 = self.velocity.rotate(theta)
            new_vel2 = self.velocity.rotate(-theta)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            new1 = Asteroid(self.position[0], self.position[1], new_radius)
            new2 = Asteroid(self.position[0], self.position[1], new_radius)
            new1.velocity = new_vel1 * 1.2
            new2.velocity = new_vel2 * 1.2
