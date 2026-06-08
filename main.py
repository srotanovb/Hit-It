from turtle import *
class sprite(Turtle):
    def __init__(self,x,y,step,shape,color):
        super().__init__()
        self.penup()
        self.speed(3)
        self.goto(x,y)
        self.color(color)
        self.shape(shape) 
        self.step = step

    def is_collidi(self, sprite):
        dis = self.distance(sprite.xcor(),sprite.ycor())
        if dis < 30:
            return True
        else:
            return False

    def move_up(self):
        self.goto(self.xcor(),self.ycor() + self.step)
    def move_down(self):
        self.goto(self.xcor(),self.ycor() - self.step)

    def move_left(self):
        self.goto(self.xcor() - self.step,self.ycor())
        
    def move_right(self):
        self.goto(self.xcor() + self.step,self.ycor())

    def set_move(self, x_start, y_start, x_end, y_end):
        self.x_start = x_start
        self.y_start = y_start
        self.x_end = x_end
        self.y_end = y_end
        self.goto(x_start, y_start)
        self.setheading(self.towards(x_end,y_end))

    def meke_step(self):
        self.forward(self.step)
        if self.distance(self.x_end, self.y_end) < self.step:
            self.set_move(self.x_end, self.y_end, self.x_start, self.y_start)

goal = sprite(0,200,12,'triangle','green')
barrier = sprite(200,0,12,'square','red')
barrier.set_move(200,0,-200,0)
barrier1 = sprite(-100,75,12,'square','red')
barrier1.set_move(-100,75,100,75)
pleyer = sprite(75,-100,10,'circle','orange')

skr = pleyer.getscreen()
skr.listen()

skr.onkey(pleyer.move_up, 'Up')
skr.onkey(pleyer.move_down, 'Down')
skr.onkey(pleyer.move_left, 'Left')
skr.onkey(pleyer.move_right, 'Right')

totel = 0

while totel < 3:
    barrier.meke_step()
    barrier1.meke_step()
    if pleyer.is_collidi(goal):
        pleyer.goto(0,200)
        totel += 1
    if pleyer.is_collidi(barrier or barrier1):
        goal.hideturtle()
        break

barrier.hideturtle()
barrier1.hideturtle()
