import turtle

# Create a turtle object
t = turtle.Turtle()

# Loop 4 times to draw each side of the square
for _ in range(4):
    t.forward(100)  # Move forward by 100 units
    t.right(90)     # Turn right by 90 degrees

# Keep the window open until clicked
turtle.done()
