import serial
import pygame
import time

port = 'COM7' 
baudrate = 9600
pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Code breaker Game")

clock = pygame.time.Clock()
running = True
try:
    ser = serial.Serial(port, baudrate,timeout=1)
    time.sleep(2)
except serial.SerialException:
    print(f"Could not open serial port {port}")
    running = False

states = {0: "Code input", 1: "Code checking", 2: "Win! : )", 3: "Lose :'("}
current_state = 0
pointer = 0
code = []
found_code = []
timer = 0
color = (50, 50, 200)
received_data = ""
game_time = 30000  # 30 seconds

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONUP:
            mouse_pos = pygame.mouse.get_pos()
            if 350 <= mouse_pos[0] <= 450 and 500 <= mouse_pos[1] <= 550:
                if current_state == 0:
                    timer = pygame.time.get_ticks()
                    current_state = 1
                
                elif current_state in [2, 3]:
                    current_state = 0
                
                
    screen.fill(color)
    screen.blit(pygame.font.Font(None, 74).render(states[current_state], True, (255, 255, 255)), (200, 100))
    if current_state != 1: pygame.draw.rect(screen,(50,50,50),(350,500,100,50),0,10)
    match current_state:
        case 0:
            found_code = []
            screen.blit(pygame.font.Font(None, 36).render("Input Code (at most 7 values): " + ' '.join(map(str, code)), True, (255, 255, 255)), (100, 200))
            screen.blit(pygame.font.Font(None, 24).render("Submit", True, (255, 255, 255)), (360, 510))
            if ser.in_waiting > 0:
                data = int(ser.readline().decode('utf-8').strip())
                if len(code) < 7:
                    code.append(data)
                else:
                    current_state = 1
        case 1:
            if ser.in_waiting > 0:
                received_data = int(ser.readline().decode('utf-8').strip())
                if abs(received_data - code[pointer]) <= 3:
                    found_code.append(code[pointer])
                    pointer += 1
                    color = (0,255,0)
                    if pointer >= len(code):
                        current_state = 2
                        pointer = 0
                        color = (50, 50, 200)
                    
                else:
                    distance = abs(received_data - code[pointer])
                    if pygame.time.get_ticks() - timer > game_time:
                        current_state = 3
                        pointer = 0
                        color = (50, 50, 200)
                    if distance <= 30 and distance > 15:
                        color = (255,17*(30-distance) , 0)
                    elif distance <= 15 and distance > 3:
                        color = (255 - 17*(15-distance), 255, 0)
                    else:
                        color = (255, 0, 0)
            screen.blit(pygame.font.Font(None, 36).render(f"Received: {received_data}", True, (255, 255, 255)), (100, 200))
            screen.blit(pygame.font.Font(None, 36).render(f"Time remaining: {round((game_time - pygame.time.get_ticks() + timer)/1000,2)}s", True, (255, 255, 255)), (300, 400))
            screen.blit(pygame.font.Font(None, 36).render("Code found:" + ' '.join(map(str, found_code)) , True, (255, 255, 255)), (100, 230))

        case 2:
            color = (50, 50, 200)
            screen.blit(pygame.font.Font(None, 24).render("Menu", True, (255, 255, 255)), (360, 510))
            screen.blit(pygame.font.Font(None, 48).render("Congratulations! You cracked the code!", True, (255, 255, 255)), (100, 300))
            screen.blit(pygame.font.Font(None, 36).render("The code was: " + ' '.join(map(str, found_code)), True, (255, 255, 255)), (100, 350))
            code = []
        case 3:
            color = (50, 50, 200)
            screen.blit(pygame.font.Font(None, 24).render("Menu", True, (255, 255, 255)), (360, 510))
            screen.blit(pygame.font.Font(None, 48).render("Better luck next time!", True, (255, 255, 255)), (100, 300))
            screen.blit(pygame.font.Font(None, 36).render("The code was: " + ' '.join(map(str, found_code)), True, (255, 255, 255)), (100, 350))
            code = []
    pygame.display.flip()
        
ser.close()