# **Queen's Quest**
**Learn backtracking through the famous N-queens problem!**

**CISC-121 | Queen's University**

## 🎬 Demo Video

[Watch the Project Demonstration](https://drive.google.com/file/d/1UFbmKBaG6AImL0Y3BZE0l20jwcTc6_B5/view?usp=sharing)

## Project Description

Queen's Quest is a Python application built with Gradio that helps students and anyone interested in computer science learn backtracking through an interactive game based on the well known N-queens problem. Users begin with a basic 4x4 chess board, and as they solve each board new sizes are unlocked. Each turn, the user can choose between placing a queen, marking a location as unsafe, or backtracking. Three levels of difficulty add an extra challenge for those looking to master the concept of backtracking and recursion by limiting the number of mistakes that are allowed.

## Screenshots



*Figure 1: Title screen with the first three levels unlocked.*

<img width="827" height="279" alt="interface" src="title-screen.png" />


*Figure 2: Working through the 6x6 board.*
<img width="822" height="482" alt="result" src="gameplay.png" />

*Figure 3: Solved 7x7 board.*
<img width="823" height="497" alt="result" src="solved.png" />

## Features

- Choose size of board before starting (must unlock bigger boards by solving smaller ones).
- Select difficulty (number of lives) before starting.
- Place queens on safe tiles.
- Mark tiles as unsafe.
- Backtrack by clearing the row and moving up on previous row.
- Lose lives by attempting illegal moves. Queen making the move illegal is highlighted to help the user.
- Watch the solution if stuck.

## Technologies Used

- Python
- Gradio
- Pillow

## Installation and Running the Application

### Prerequisites

- Python 3
- Gradio
- Pillow

### Step 1: Clone the repository

`git clone https://github.com/linus-riedl/queens-quest`

### Step 2: Install dependencies

`pip install -r requirements.txt`

### Step 3: Run the application

`python app.py`

## Lessons Learned

While developing this application, I learned how to connect Python functions, which represented the movement of chess pieces on a board to solve the N-queen problem, to a graphical user interface using Gradio. I also learned that while it is important to come up with a clear plan before beginning a project, the final product will always be slightly different from what was originally planned. For example, in this project I had planned to have extra buttons for switching rows and columns. However, I realised while coding the game logic functions that it would be better to integrate these features directly into the queen placing, unsafe marking and backtracking functions.

I also learned about the importance of testing to ensure the app works as designed in every possible case. One of the first bugs that I noticed during testing was that tiles did not get marked as unsafe after backtracking. Only the tiles which were explicitly marked as unsafe by the user were marked as such. I resolved this issue by marking tiles which were determined to be unsafe through backtracking automatically before moving on to the next column.

Another bug that I encountered was that the backgrounds of the queens and "ghost queen" were not transparent. To solve this, I learned about the concept of a mask to hide the background.

A final bug that was caught, this time through negative testing, was that the solution would keep playing after the user pressed the home button if it had not fully played out. Then, when the user attempted to start a new game the board would still be getting updated through the show_solution() function. To fixed this, I initially thought of disabling all buttons while the solution played out. However, this could be annoying for a user if they have to watch a full solution on a big board before being able to continue. Instead, I learned about the "cancels" parameter on Gradio buttons through its documentation, and I was able to make pressing any buttons cancel the playing of the solution.

In conclusion, this project was a great way to learn about common testing techniques like white and black box testing, tracing, and negative testing. If I were to redo this project, I would have considered adding unit tests as new features were developed to catch bugs as soon as they developed.

### Test Case Overview

| Test Case | Expected Result | Initial Result | Final Status |
|---|---|---|---|
| Press 'Home' while solution is being shown | Solution stops playing | Solution kept playing when new level was started | Fixed |
| Place queen past edge of board | Move not allowed, lose life | Successful | Pass |
| Backtrack at end of row | Move to previous row, columns before are marked unsafe | Column to the left not marked unsafe | Fixed |
| 'Ghost' queen appearance | Semitransparent with transparent background | Semitransparent with white and grey background | Fixed |
| Place queen in unsafe location | Life lost, user warned, targeted square shown | Successful | Pass |
| Mark safe location as unsafe | Life lost, user warned | Successful | Pass |

## Opportunities

In the future, I would like to extend this application in a few key ways.

First, the user interface could be improved to look a lot cleaner and be more intuitive. To figure out what changes would be most helpful, alpha testing could be employed to gather feedback on the application.

Another change that has potential is adding more twists to the game. Things like trying the problem with another type of chess piece, starting on a different spot on the board, or having time limits could make the game even more engaging and interactive.

Finally, I would consider allowing the user to upload their own image instead of the queen, to make the game more visually appealing and add an extra interactive feature.

## Wins

I am particularly proud of how I was able to integrate multiple in-class lessons and homework assignments into one project. Backtracking was of course the main inspiration, but I also generated the chess board using two nested loops similar to the collage of images, filtered the chess piece using Pillow to make it appear as a "ghost", and used Gradio to make an interactive user interface.

The most rewarding technical feature was the ability to play the solution. I was happy with the way the solution is found in a very short function, and how that is connected to the UI with a 500ms timer that waits before playing the next move. I initially expected this to be a difficult task, but it went quite smoothly.

Finding and fixing unexpected bugs like missing unsafe markers and backgrounds not being transparent also helped me become more confident in my programming and problem-solving abilities.

## About the Developer

**Linus Riedl**

CISC-121 | Queen's University
First year student studying Biology and Computing.

## Acknowledgements

Claude AI was used to assist with the CSS in `app.py`.