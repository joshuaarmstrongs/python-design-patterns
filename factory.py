class Dog:
    def speak(self): return "Woof"
class Cat:
    def speak(self): return "Meow"
def make(pet):
    return {"dog": Dog, "cat": Cat}[pet]()
