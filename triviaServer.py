import threading
import socket
import time


host = '127.0.0.1' #localhost
port = 55555

#make the TCP socket and start listening
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, port))
server.listen()

# questionsList and answersList are used by checkAnswer() -- the index for matching questions and answers are the same
questionsList = [
    "Is the Pacific larger than the Atlantic?",
    "Do penguins live in the Arctic?",
    "Can humans breathe underwater without equipment?",
    "Is Mount Everest the tallest mountain?",
    "Do spiders have six legs?",
    "Can plants perform photosynthesis?",
    "Is the Great Wall of China visible from space?",
    "Do dolphins belong to the mammal family?",
    "Can lightning strike the same place twice?",
    "Is water made of hydrogen and oxygen?"
]

answersList = [
    "True",
    "False",
    "False",
    "True",
    "False",
    "True",
    "False",
    "True",
    "True",
    "True"
]

running = True

# one thread per client/player, handles sending questions and receiving answers
def playerInteraction(client):
    currentQuestion = 0 #the index of the question/answer
    global running
    while running: 
        try:
            time.sleep(1.5) #pause for previous result to be read
            question = questionsList[currentQuestion]
            client.send(question.encode('ascii')) #send the question to client

            answer = client.recv(1024).decode('ascii') #receive and decode answer

            if (checkAnswer(answer, currentQuestion)): # check answer with checkAnswer(), send correctness to client
                client.send("Correct".encode('ascii'))
            else:
                client.send("Incorrect".encode('ascii'))

            currentQuestion += 1 #pick next question or go back to first
            if (currentQuestion >= len(questionsList)):
                currentQuestion = 0
        except:
            client.close()
            break

# main function, it builds the interaction threads with each client
def startUp():

    while running:
        client, address = server.accept()
        print(f'Connect with {str(address)}')

        client.send("Connected To Game Server".encode('ascii'))
        time.sleep(0.5) # wait half a second for connection message to be read before first question is sent

        thread = threading.Thread(target=playerInteraction, args=(client,)) #make the interaction thread
        thread.start()

# use answersList to check if provided answer is correct or not
def checkAnswer(answer, question):
    if (answer == answersList[question]):
        return True
    else:
        return False
    
startUp()