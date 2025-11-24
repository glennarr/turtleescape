import turtle
import random

turtle.setup(400,500)                
wn = turtle.Screen()                 
wn.bgcolor("pink")             
tess = turtle.Turtle()  
maze_maker = turtle.Turtle()
maze_maker.pensize(5)
maze_maker.speed = 0
tess.color("purple")
tess.shape("turtle")
tess.penup()
tess.turtlesize(0.6)
tess.goto(0, 5)



global wall_length
start_x, start_y = maze_maker.pos()
wall_length = 5
width = 10



#make doors
def make_door():
   random_number = random.randint(25, (wall_length - 50))
   maze_maker.forward(random_number)
   print (random_number)
   maze_maker.penup()
   maze_maker.forward(25)
   maze_maker.pendown()
   yes_no = random.randint (1, 2)
   if yes_no == 1:
      maze_maker.right(90)
      maze_maker.forward(16)
      maze_maker.backward(16)
      maze_maker.left(90)
      maze_maker.forward(wall_length - random_number - 25)
   else:
      maze_maker.forward(wall_length - random_number - 25)
      
#make doors no wall
def make_door_no_wall():
   random_number = random.randint(25, (wall_length - 50))
   maze_maker.forward(random_number)
   print (random_number)
   maze_maker.penup()
   maze_maker.forward(25)
   maze_maker.pendown()
   maze_maker.forward(wall_length - random_number - 25)



#build maze
maze_maker.left(90)
maze_maker.goto(0,5)
maze_maker.forward(wall_length)
for i in range (20):
   maze_maker.right(90)
   wall_length += width
   maze_maker.forward(wall_length)

for i in range (3):
   maze_maker.right(90)
   wall_length += width
   choice = random.randint(1, 4)
   if choice == 1 or choice == 2:
      make_door_no_wall()
      print("yes")
   else:
      print("no")
      maze_maker.forward(wall_length)
      maze_maker.right(90)
      wall_length += width
      maze_maker.forward(wall_length)
      maze_maker.right(90)
      wall_length += width
      make_door_no_wall()
for i in range (15):
   maze_maker.right(90)
   wall_length += width
   choice = random.randint(1, 4)
   if choice == 1 or choice == 2:
      make_door()
      print("yes")
   else:
      print("no")
      maze_maker.forward(wall_length)
      maze_maker.right(90)
      wall_length += width
      maze_maker.forward(wall_length)
      maze_maker.right(90)
      wall_length += width
      make_door()



def h1():
    old_x, old_y = tess.pos()
    tess.forward(5)
    


def h2():
    tess.left(45)

def h3():
    tess.right(45)
   

#game player setup
def h1():
   tess.forward(5)

def h2():
   tess.left(45)

def h3():
   tess.right(45)

def h4():
    wn.bye()                      

wn.onkey(h1, "Up")
wn.onkey(h2, "Left")
wn.onkey(h3, "Right")
wn.onkey(h4, "q")


wn.listen()
wn.mainloop()
