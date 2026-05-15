# Flower Shop Game 🌸

## Project Description

Flower Shop Game is a simple game developed using Python and Pygame.
In this game, the player works in a flower shop and serves customers by giving them the correct flowers.
Customers randomly request flowers, and the player must click the correct flower to earn money and increase the score.
Wrong selections reduce the score.

The project was created as a final project for the Introduction to Programming 2 course.

---

## Features

* Random customer flower orders
* Interactive flower selection using mouse clicks
* Score and money system
* High score saving using JSON
* Object-Oriented Programming (OOP)
* Clean modular structure
* Exception handling

---

## Technologies Used

* Python
* Pygame
* JSON

---

## Project Structure

```txt
Flower/
│
├── main.py
├── game.py
├── flower.py
├── customer.py
├── utils.py
│
├── data/
│   └── scores.json
│
├── assets/
│   └── flowers/
│       ├── rose.png
│       ├── tulip.png
│       └── lily.png
```

---

## How to Run the Project

### 1. Install Python

Download Python from the official website.

### 2. Install Pygame

Open terminal and run:

```bash
pip install pygame
```

### 3. Run the Game

```bash
python main.py
```

---

## Gameplay

1. The customer requests a flower.
2. The player clicks one of the flowers.
3. Correct choices increase the score and money.
4. Wrong choices decrease the score.
5. High score is automatically saved in a JSON file.

---

## OOP Concepts Used

The project uses Object-Oriented Programming concepts such as:

* Classes
* Objects
* Encapsulation
* Modular programming

Main classes used in the project:

* Flower
* Customer
* Game

---

## Data Storage

The project uses a JSON file to store the high score.

Example:

```json
{
  "highscore": 100
}
```

---

## Exception Handling

The game uses try-except blocks to prevent crashes when loading score data.

Example:

---

## Team Member

* Yeltay Olzas
* Olzhas Krash
* Olzhik Krash

---

## Future Improvements

* Add background music
* Add timer system
* Add game menu
* Add game over screen
* Add more flower types
* Improve graphics and animations

---

## Conclusion

This project helped improve programming skills in Python, game development basics, file handling, and Object-Oriented Programming using Pygame.
