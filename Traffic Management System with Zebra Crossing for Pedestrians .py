import pygame
import random
from collections import deque
pygame.init()
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 700
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
GRAY = (200, 200, 200)
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Traffic Management System")
clock = pygame.time.Clock()
ambulance_image = pygame.image.load("ambulance.jpeg")
ambulance_image = pygame.transform.scale(ambulance_image, (50, 25))
car_image = pygame.image.load("car.jpeg")
car_image = pygame.transform.scale(car_image, (40, 20))
class TrafficLight:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.state = "RED"
    def draw(self):
        color = RED if self.state == "RED" else GREEN
        pygame.draw.circle(screen, color, (self.x, self.y), 20)
class Vehicle:
    def __init__(self, vehicle_id, vehicle_type, x, y, direction):
        self.id = vehicle_id
        self.type = vehicle_type
        self.x = x
        self.y = y
        self.direction = direction
        self.image = ambulance_image if vehicle_type == "ambulance" else car_image
        self.speed = 2 if vehicle_type == "ambulance" else 1
    def move(self):
        if self.direction == 'N':
            self.y -= self.speed
        elif self.direction == 'S':
            self.y += self.speed
        elif self.direction == 'E':
            self.x += self.speed
        elif self.direction == 'W':
            self.x -= self.speed
    def is_out_of_bounds(self):
        return (
            self.y < 0 or self.y > SCREEN_HEIGHT or
            self.x < 0 or self.x > SCREEN_WIDTH
        )
    def draw(self):
        screen.blit(self.image, (self.x, self.y))
north_south_lights = [
    TrafficLight(500, 250),
    TrafficLight(500, 450),
]
east_west_lights = [
    TrafficLight(400, 350),
    TrafficLight(600, 350),
]

vehicle_queues = {
    'N': deque(),
    'S': deque(),
    'E': deque(),
    'W': deque()
}

def add_vehicle(vehicle_type, direction):
    vehicle_id = random.randint(1000, 9999)

    if direction == 'N':
        vehicle = Vehicle(vehicle_id, vehicle_type, 550, 650, 'N')
    elif direction == 'S':
        vehicle = Vehicle(vehicle_id, vehicle_type, 400, 50, 'S')
    elif direction == 'E':
        vehicle = Vehicle(vehicle_id, vehicle_type, 50, 320, 'E')
    else:
        vehicle = Vehicle(vehicle_id, vehicle_type, 950, 370, 'W')

    vehicle_queues[direction].append(vehicle)

def draw_roads():
    screen.fill(GRAY)
    pygame.draw.rect(screen, BLACK, (400, 0, 200, 700))
    pygame.draw.rect(screen, BLACK, (0, 300, 1000, 100))

    for i in range(0, 700, 50):
        pygame.draw.rect(screen, WHITE, (495, i, 10, 40))

    for i in range(0, 1000, 50):
        pygame.draw.rect(screen, WHITE, (i, 346, 40, 10))

    pygame.draw.rect(screen, WHITE, (400, 280, 200, 20))

pedestrian_timer = 300
pedestrian_active = False

def move_vehicles():
    global pedestrian_active

    for direction, queue in vehicle_queues.items():
        for vehicle in list(queue):

            if pedestrian_active:
                if direction in ['N', 'S']:
                    if 400 < vehicle.x < 600 and 260 < vehicle.y < 320:
                        continue
                elif direction in ['E', 'W']:
                    if 480 < vehicle.x < 520 and 0 < vehicle.y < 300:
                        continue

            if direction in ['N', 'S']:
                light_state = any(light.state == "GREEN" for light in north_south_lights)
            else:
                light_state = any(light.state == "GREEN" for light in east_west_lights)

            if light_state or vehicle.type == "ambulance":
                vehicle.move()

            if vehicle.is_out_of_bounds():
                queue.popleft()

font = pygame.font.Font(None, 36)

def draw_countdown(x, y, time_left):
    text = font.render(str(time_left), True, WHITE)
    screen.blit(text, (x, y))

def main():
    global pedestrian_timer, pedestrian_active

    running = True
    phase_duration = 600
    timer = phase_duration
    current_phase = "NS"

    add_vehicle("ambulance", "N")

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c:
                    add_vehicle("car", random.choice(['N', 'S', 'E', 'W']))
                elif event.key == pygame.K_a:
                    add_vehicle("ambulance", random.choice(['N', 'S', 'E', 'W']))

        move_vehicles()
        draw_roads()

        for light in north_south_lights + east_west_lights:
            light.draw()

        for queue in vehicle_queues.values():
            for vehicle in queue:
                vehicle.draw()

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
