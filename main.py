import pygame

robot_x = 400
robot_y = 300
robot_radius = 20

pygame.init()

screen = pygame.display.set_mode((800, 600))

clock = pygame.time.Clock() #related to frame rate
pygame.display.set_caption("Robot Simulator")
running = True
while running:
    #check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #background color
    screen.fill((30, 30, 30)) # Fill the screen with color

    
    #draw the robot
    pygame.draw.circle(screen,(30,200,100),
                       (robot_x,robot_y),robot_radius)

    # display what we have drawn
    pygame.display.flip()

    # Limit to 60 FPS
    clock.tick(60) 
pygame.quit()