import turtle

# Set up the screen
win = turtle.Screen()
win.setup(width=800, height=600)
win.title("Turtle Star")
win.bgcolor("light blue")

# Create a new turtle object
star = turtle.Turtle()

# Function to draw a star
def draw_star(turtle, size):
    angle = 144
    turtle.fillcolor('yellow')
    turtle.begin_fill()
    for _ in range(5):
        turtle.forward(size)
        turtle.right(angle)
        turtle.forward(size)
        turtle.left(72)
    turtle.end_fill()

# Draw a star
draw_star(star, 100)

# Keep the window open
turtle.done()