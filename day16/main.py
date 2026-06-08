import turtle
def draw_square(t, size):
    for i in range(4):
        t.forward(size)
        t.left(90)
def main():
    window = turtle.Screen()
    window.bgcolor("lightblue")
    t = turtle.Turtle()
    t.shape("turtle")
    t.color("red")
    t.speed(1)
    draw_square(t, 100)
    window.mainloop()
if __name__ == "__main__":
    main()