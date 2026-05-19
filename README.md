# Overview

Very simple set of programs that pass questions and answers back and forth. Start triviaServer.py before starting triviaClient.py. make sure both programs are run on devices in the same network.

The purpose of the program was to experiment and learn about the Pygame, Socket, and Threading libraries

[Software Demo Video](https://youtu.be/rOg5ztiVAbo)

# Network Communication

This has Client/Server architecture

TCP was used, using localHost ('127.0.0.1') and port 55555

The messages sent back and forth are strings, using the .encode('ascii')/.decode('ascii') methods

# Development Environment

I used several youtube tutorials (neuralNine, baraltech, dafluffyPotato), W3Schools, pygame.org and ChatGPT(to generate yes/no questions, not code)

Program written in Python3, using the Time, Threading, Socket, and Pygame libraries.

# Useful Websites

* [Web Site Name](https://www.w3schools.com/python/default.asp)
* [Web Site Name](http://pygame.org)
* [Web Site Name](http://youtube.com)
* [Web Site Name](https://docs.python.org/3/library/threading.html)

# Future Work

* Score keeping
* Player-player visiblity and interaction
* Remembering players / player scores between play sessions