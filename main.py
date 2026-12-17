import pygame
import math

robot_x = 400
robot_y = 300
robot_angle = 0
robot_radius = 20
linear_speed    = 100
angular_speed = math.pi / 2


#open the window
pygame.init()

screen = pygame.display.set_mode((800, 600))

clock = pygame.time.Clock() #related to frame rate
pygame.display.set_caption("Robot car Simulator")

running = True
while running:
    dt = clock.tick(30)/1000
    # Amount of seconds between each loop    
    #check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

#now we need to update the robot's position based on the pc keys

    keys =pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        robot_angle -= angular_speed *dt

    if keys[pygame.K_RIGHT]:
        robot_angle += angular_speed *dt

    if keys[pygame.K_UP]:
        robot_x += linear_speed * math.sin(robot_angle) * dt
        robot_y += linear_speed * math.cos(robot_angle) * dt

    
 # the speed is V= Vxsin(a)x + Vycos(a)y, so the new added distance is Vdt= Vxsin(a)dt and Vycos(a)dt
 # so xnew = x + Vxsinc(a)dt and Ynew= y +Vycos(a)dt

    #background color and graphics
    screen.fill((16, 24, 32))

# Draw a coordinate grid
    for grid_x in range(0, 800, 40):
        pygame.draw.line(screen, (37, 54, 66),
                        (grid_x, 0), (grid_x, 600))

    for grid_y in range(0, 600, 40):
        pygame.draw.line(screen, (37, 54, 66),
                        (0, grid_y), (800, grid_y))
        
        
        #draw the robot
        pygame.draw.circle(screen, (32, 61, 70),
                    (robot_x, robot_y), robot_radius)

        pygame.draw.circle(screen, (101, 223, 194),
                    (robot_x, robot_y), robot_radius, 2)

    heading_x = robot_x +robot_radius * math.sin(robot_angle)
    heading_y = robot_y +robot_radius * math.cos(robot_angle)

    #draw the heading line
    pygame.draw.line(screen,(255,255,255), 
                     (robot_x,robot_y),(heading_x,heading_y),4)
    #screen	Drawing surface
    #(255, 255, 255)	White color
    #(robot_x, robot_y)	Starting point
    #(heading_x, heading_y)	Ending point
    #3	Line thickness in pixels

    # display what we have drawn
    pygame.display.flip()

    # Limit to 60 FPS
    
pygame.quit()

#close the window