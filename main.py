import pygame
import math
import random


#variables:
wheel_radius = 5
axle_width = 30
robot_x = 400
robot_y = 300
robot_angle = 0
robot_radius = 20

drive_wheel_speed = 12.0
turn_wheel_speed = 4.5


obstacles = []
attempts = 0

while len(obstacles) < 5 and attempts < 100:

    attempts += 1

    width = random.randint(50, 150)
    height = random.randint(50, 150)

    x = random.randint(0, 800 - width)
    y = random.randint(0, 600 - height)

    obstacle = pygame.Rect(x, y, width, height)
    closest_x = max(obstacle.left, min(robot_x, obstacle.right))
    closest_y = max(obstacle.top, min(robot_y, obstacle.bottom))
    
    dx = robot_x - closest_x
    dy = robot_y - closest_y

    distance = math.sqrt(dx**2 + dy**2)

    if distance >= robot_radius:
        obstacles.append(obstacle)




#open the window
pygame.init()

screen = pygame.display.set_mode((800, 600))

clock = pygame.time.Clock() #related to frame rate
pygame.display.set_caption("Robot car Simulator")

running = True

while running:
    #preserve intial position
    initial_x = robot_x
    initial_y = robot_y
    omega_left = 0.0
    omega_right = 0.0

    

    dt = clock.tick(60)/1000
    # Amount of seconds between each loop    
    #check for events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

#now we need to update the robot's position based on the pc keys

    keys =pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
            omega_left -= turn_wheel_speed
            omega_right += turn_wheel_speed

    if keys[pygame.K_RIGHT]:
        omega_right -= turn_wheel_speed
        omega_left += turn_wheel_speed

    if keys[pygame.K_UP]: 
        omega_right += drive_wheel_speed
        omega_left += drive_wheel_speed

    if keys[pygame.K_DOWN]: 
        omega_right -= drive_wheel_speed
        omega_left -= drive_wheel_speed    
 
    robot_angle += (wheel_radius / axle_width) * (omega_right - omega_left) *dt

    robot_x += (wheel_radius / 2) * (omega_right + omega_left) * math.sin(robot_angle) * dt
    robot_y += (wheel_radius / 2) * (omega_right + omega_left) * math.cos(robot_angle) * dt
 # the speed is V= Vxsin(a)x + Vycos(a)y, so the new added distance is Vdt= Vxsin(a)dt and Vycos(a)dt
 # so xnew = x + Vxsinc(a)dt and Ynew= y +Vycos(a)dt


    #check and limit the robot's space.
    #correct order is, after movement, check if it's withing range, and draw.
    #constraintsa are: robot radius < x < 800 - radius 
    # and radius < y< 600 - radius

    if robot_x < robot_radius:
        robot_x = robot_radius 
    if robot_x> 800 - robot_radius:
       robot_x = 800 - robot_radius
    if  robot_y < robot_radius:
        robot_y = robot_radius
    if robot_y > 600 - robot_radius:
        robot_y = 600 - robot_radius

    for obstacle in obstacles:
        closest_x = max(obstacle.left, min(robot_x, obstacle.right))
        closest_y = max(obstacle.top, min(robot_y, obstacle.bottom))
        
        dx = robot_x - closest_x
        dy = robot_y - closest_y

        distance = math.sqrt(dx**2 + dy**2)

# check if the robot collides with obstacle
#distance chould be  > or = radius to avoid collision
        if distance < robot_radius:
            print("Collision detected!")
            robot_x = initial_x
            robot_y = initial_y
            break

    #background color and graphics
    screen.fill((16, 24, 32))

# Draw a coordinate grid
    for grid_x in range(0, 800, 40):
        pygame.draw.line(screen, (37, 54, 66),
                        (grid_x, 0), (grid_x, 600))

    for grid_y in range(0, 600, 40):
        pygame.draw.line(screen, (37, 54, 66),
                        (0, grid_y), (800, grid_y))

    for obstacle in obstacles:
        pygame.draw.rect(screen, (82, 103, 121), obstacle)
        
    #draw the robot
    pygame.draw.circle(screen, (32, 61, 70),
                (robot_x, robot_y), robot_radius)

    pygame.draw.circle(screen, (101, 223, 194),
                (robot_x, robot_y), robot_radius, 2)

    heading_x = robot_x +robot_radius * math.sin(robot_angle)
    heading_y = robot_y +robot_radius * math.cos(robot_angle)

    #LETS DAW WHEELS
    left_wheel_x = robot_x +axle_width / 2 * math.cos(robot_angle)
    left_wheel_y = robot_y -axle_width / 2 * math.sin(robot_angle)
    right_wheel_x = robot_x -axle_width / 2 * math.cos(robot_angle)
    right_wheel_y = robot_y +axle_width / 2 * math.sin(robot_angle)

    wheel_dx = wheel_radius * math.sin(robot_angle)
    wheel_dy = wheel_radius * math.cos(robot_angle)

    for wheel_x, wheel_y in [
        (left_wheel_x, left_wheel_y),
        (right_wheel_x, right_wheel_y)
    ]:
        pygame.draw.line(
            screen, (150, 160, 170),
            (wheel_x - wheel_dx, wheel_y - wheel_dy),
            (wheel_x + wheel_dx, wheel_y + wheel_dy),
            6
        )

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