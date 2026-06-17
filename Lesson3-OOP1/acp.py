# Creating a Robot class
class Robot:
    def introduce(self, name):
        print("Hello, my name is", name)


# Creating objects
tom = Robot()
jerry = Robot()

# Robots introducing themselves
tom.introduce("Tom")
jerry.introduce("Jerry")