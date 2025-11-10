CSCI 355 – Project 2: 8 Puzzle Solver
Project Title: 8 Puzzle Solver using A* Search
Student: Schyler Hercules
Student ID: 1336291
Course: CSCI 355 – Artificial Intelligence
Date: November 9 2025

For this project, I made a program that solves the 8 puzzle using the A* search algorithm. I used Python and Flask to make a small web app that shows how the puzzle is solved step by step. The A* algorithm uses something called the Manhattan distance to guess how far each tile is from where it should be. My code finds the fastest way to reach the goal and then shows every move in the browser.

The 8 puzzle is a small game with 8 numbered tiles and one empty space. You move the tiles around until they match the goal layout. The goal of this project was to make a program that can solve it automatically using A*.
I used Python for the main code and Flask for the front end so it could run on a local website. This project helped me learn more about search algorithms and how to connect the backend with a simple visual display.
The puzzle is made up of a 3x3 grid. It starts in a random order, and you need to slide the tiles until they match the goal order (1 - 8 with the blank at the end). Normal algorithms like DFS or BFS would take forever to solve because they check every possible path. A* is better because it’s smart , it uses a formula that adds the moves already made and how far away the puzzle is from being solved. That’s called the heuristic. For this project, I used the Manhattan distance, which just means adding up how far each tile is (up, down, left, right) from where it should be.

Here’s how my project works:
Start State: A random puzzle layout
Goal State: Tiles in order 1- 8, blank in the last spot
Moves: The blank tile can move up, down, left, or right
Cost: Each move costs 1
Heuristic: Manhattan distance (used to estimate how close we are to the goal)


 PEAS Description
Performance: Solve the puzzle as fast as possible with the fewest moves
Environment: 3x3 board with 8 tiles and one blank
Actuators: Functions that move the blank tile
Sensors: Reading the puzzle layout from a string of numbers
The algorithm was written in my solver.py file. It uses two lists:
One list for states it still has to check (open list)
One list for states it already checked (closed list)
The algorithm picks the state with the smallest value of f(n) = g(n) + h(n), where
g(n) = number of moves so far
h(n) = Manhattan distance (tiles left to fix)
It keeps expanding states until it reaches the goal and then shows the full path from start to finish.

Project Results
The program works and finds the correct solution every time. When I first tested it, the puzzle wasn’t showing up at all ,instead it was showing a completely different image. That turned out to be a spelling mistake in my HTML file. Once I fixed that, everything worked fine. The web app has two buttons: one to randomize the puzzle and another to solve it. When you click “Solve,” it runs the A* algorithm and then animates the moves until it reaches the goal state. The solver runs fast, and the Flask part makes it easy to use from a browser.
YouTube Link: to be added
GitHub Link: to be added

All code in this project was written completely by me except the front end part of this assignment. using Python documentations from sites like youtube for reference. The A* The algorithm in solver.py was fully written from scratch. 


Issues
Early versions had a spelling mistake that caused the wrong image to load, but this has been fixed.
The solver can take a few seconds for harder start states.

Future Improvements
Add a 15-puzzle version, Add timer and move counter, Add better visual animations

Conclusion
This project helped me understand how A* search really works. The Manhattan distance makes the algorithm smarter because it always picks the move that looks closest to the goal. I also learned how one small mistake (like a spelling error) can break a whole project. In the future, I might try to make the same solver for a bigger version like the 15-puzzle or add more design features to the website.
