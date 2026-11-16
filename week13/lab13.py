#1

class Flyer:
    def fly(self):
        return "Flying high!"


class Swimmer:
    def swim(self):
        return "Swimming fast!"


class Duck(Flyer, Swimmer):
    def quack(self):
        return "Quack!"


duck = Duck()

print(duck.fly())
print(duck.swim())
print(duck.quack())

#2

class MusicPlayer:
    def __init__(self, playlist_name):
        self.playlist_name = playlist_name

    def play_music(self):
        print("Playing", self.playlist_name)


class GPS:
    def __init__(self, destination):
        self.destination = destination

    def navigate(self):
        print("Navigating to", self.destination)


class SmartCar(MusicPlayer, GPS):
    def __init__(self, playlist_name, destination, car_model):
        MusicPlayer.__init__(self, playlist_name)
        GPS.__init__(self, destination)
        self.car_model = car_model


car = SmartCar("Road Trip Hits", "Downtown", "Model 3")

print(car.car_model)
car.play_music()
car.navigate()

#3

class Dog:
    def speak(self):
        return "Woof!"

class Cats:
    def speak(self):
        return "Meow!"

class Confused_pet(Dog, Cats):
    def speak(self):
        return "What am I?!"

print(Confused_pet().speak())
print(Dog().speak())
print(Cats().speak())