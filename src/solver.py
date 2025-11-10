import matplotlib.pyplot as plt
import matplotlib.animation as animation

#zero means blank box

goal_state = "123456780" #the goal

class Node:
    def __init__(self, data, level=0, score=0):
        self.data =  data #stores the puzzle
        self.level = level #the number of moves
        self.score = 0 #the total score 

    def generate_children(self):
        #moves it in its directions
        children = []
        pos = self.data.index('0')  
        moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]  #the four directios
        x, y = divmod(pos, 3)

        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            if 0 <= nx < 3 and 0 <= ny < 3:
                new_pos = nx * 3 + ny
                new_data = list(self.data)
                new_data[pos], new_data[new_pos] = new_data[new_pos], new_data[pos]
                children.append(Node("".join(new_data), self.level + 1, 0))
        return children


class Puzzle:
    def __init__(self):
        self.open = []
        self.closed = []

    def h(self, start, goal):
        dist = 0
        for i in range(9):
            if start[i] != '0':
                goal_index = goal.index(start[i])
                x1, y1 = divmod(i,3)
                x2, y2 = divmod(goal_index,3)
                dist += abs(x1-x2) + abs(y1 -y2)
        return dist

    def f(self, start, goal):
        return self.h(start.data, goal) + start.level #f=g+h equation

    def process(self, start, goal):
        start_node = Node(start)
        goal_node = Node(goal)
        self.open.append(start_node)

        while True:
           
            self.open.sort(key=lambda x: x.score)
            cur = self.open.pop(0)
            print("\nStep:")

            print("")
            print("  | ")
            print("  | ")
            print(" \\'/ \n")
              
            for i in range(0,9,3):
                print(cur.data[i:i+3])
            self.closed.append(cur)

            if self.h(cur.data, goal) == 0:
                print("\nGoal reached :)")
                return

            for child in cur.generate_children():
                child.score = self.f(child,goal)
                if not any(c.data == child.data for c in self.closed):
                    self.open.append(child)


def to_grid(state):
    return [[int(state[i*3 + j]) for j in range(3)] for i in range(3)]

def animate_solution(states):
    fig, ax= plt.subplots()

    def update(i):
        ax.clear()
        ax.set_title(f"Step {i}")
        grid = to_grid(states[i])
        table = ax.table(
                 cellText=[[("" if v==0 else v) for v in row] for row in grid],
                        
                     loc='center', cellLoc='center', colWidths=[0.2]*3)
        
        table.scale(1,2)
        ax.axis('off')
        for r in range(3):
            for c in range(3):
                cell = table[r,c]
                if grid[r][c]==0:
                    cell.set_facecolor('#e0e0e0')
                    cell.get_text().set_text("")
                else:
                    cell.set_facecolor('#4da6ff')
                    cell.get_text().set_color('white')
                    cell.get_text().set_frontweight('bold')
        return [table]

    ani = animation.FuncAnimation(fig, update, frames=len(states), interval= 700, repeat = False)
    plt.show()
    return ani

#helper for flask
def solve_astar(start_state, goal_state="123456780"):
    """Basic version: run the puzzle and return each box as a list of steps"""
    puzzle = Puzzle()               # makes a new puzzle
    puzzle.process(start_state, goal_state)  # runs the A* search
    steps = []                      # to store the  board
    for item in puzzle.closed:      # goes through each step
        steps.append(item.data)     # saves the puzzle layout
    steps.append(goal_state)        # adds solves state
    return steps


if __name__== "__main__":
    start_state = "724506831"
    goal_state = "123456780"
    print("solving 8-puzzle with the A* algorithm...\n")

    puzzle = Puzzle()
    puzzle.process(start_state, goal_state)





    


        




