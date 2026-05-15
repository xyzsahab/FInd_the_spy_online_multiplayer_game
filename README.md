# Spy Word Multiplayer Game

A small multiplayer word game built using Python sockets and threading.

This project was made as an experiment with real-time client-server communication and multiplayer game logic. Players connect to a local server, receive secret words, and try to identify the spy through discussion and voting.

The project helped me explore:
- Socket programming
- Threading in Python
- Multiplayer communication
- Game flow management
- Client-server architecture

## How the Game Works

- One player becomes the spy.
- Regular players receive the same word.
- The spy receives a different word.
- Players discuss and try to identify the spy.
- Everyone votes at the end of the round.

## Features

- Multiplayer support using sockets
- Real-time communication
- Voting and elimination system
- Random word assignment
- Threaded client handling

## Technologies Used

- Python
- Socket Programming
- Threading

## How to Run

### Start the server
```bash
python server.py
