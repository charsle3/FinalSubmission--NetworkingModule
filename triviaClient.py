import socket
import pygame
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #make the socket and connect to server
client.connect(('127.0.0.1', 55555))

pygame.init()
screen = pygame.display.set_mode((1300, 600)) #open the interface window
pygame.display.set_caption("Network Trivia")
main_font = pygame.font.SysFont("cambria", 50)

header = main_font.render("Placeholder", True, "black") # make the global variable that will display the questions/correctness of answers
running = True

#Function contains pygame loop and event listeners
def gameLoop():
    global header
    global running

    yesButton = Button(150, 300, "Yes", "True") #make the yes/no buttons
    noButton = Button(350, 300, "No", "False")

    while running:
        screen.fill((255, 255, 255)) #white window background
        
        screen.blit(header, (50, 100)) #display the question / server message

        for event in pygame.event.get(): #listen for closing the window or clicking
            if event.type == pygame.QUIT:
                running = False #if window is closed, stop the loop and close the TCP connection and therefore the program
                client.close()
            if event.type == pygame.MOUSEBUTTONDOWN: #if a click happens, check if it happened on a button
                yesButton.checkForInput(pygame.mouse.get_pos())
                noButton.checkForInput(pygame.mouse.get_pos())

        yesButton.update() #print the buttons to the screen again
        noButton.update()

        pygame.display.flip() #update the screen
    
    pygame.quit() #shut it down

#Function is put in a thread to constantly listen for server messages
def receive():
    global header
    while True:
        try:
            header = main_font.render(client.recv(1024).decode('ascii'), True, "black") #put any server message into the global variable
        except:
            print('Goodbye') #once the connection closes, listening is no longer possible, so end the thread
            break

#Make a button class so the information associated with each button is bundled together
class Button():
    def __init__(self, x, y, text_input, output):
        self.x = x #x, and y positions
        self.y = y
        self.text_input = text_input #what's written on the button
        self.text = main_font.render(self.text_input, True, "black") #the actual surface that will be displayed
        self.text_rect = self.text.get_rect(center=(self.x, self.y)) #dimensions of surface for buttonclick detection
        self.output = output #information to be sent to server
    
    def update(self): #for displaying button in game loop
        screen.blit(self.text, self.text_rect)

    def checkForInput(self, position): #for detecting whether button press was on button in question
        global header
        if position[0] in range(self.text_rect.left, self.text_rect.right) and position[1] in range(self.text_rect.top, self.text_rect.bottom):
            client.send(self.output.encode('ascii')) #When the button is pressed, send its output to server to be checked against the question

receiveThread = threading.Thread(target=receive)
receiveThread.start() #Program starts by making a thread that will constantly listen for messages from server

gameLoop() 