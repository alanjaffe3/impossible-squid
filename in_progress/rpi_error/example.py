def calculate_happiness_percent(score, gain, multiplier):
    return f"{(score + (gain * multiplier)) / 10 * 100}%"

class Animal:
    def __init__(self, species):
        self.species = species
        self.happiness_score = 5
        self.happiness_multiplier = 1.0
        
    def speak(self):
        # This will be overridden by child classes
        pass

    def play(self):
        print(f"\nWould you like to play with the {self.species}?")
        choice = input("Yes or No: ").strip().lower()

        if choice == "yes":
            self.happiness_gain = min(self.happiness_score + 2, 10)
            print("Yay! That was fun.")
        elif choice == "no":
            self.happiness_gain = max(self.happiness_score - 2, 0)
            print("Aww, maybe next time.")
        
        # Calling our external FP function
        status = calculate_happiness_percent(self.happiness_score, self.happiness_gain, self.happiness_multiplier)
        print(f"Current Mood: {status}")


class Dog(Animal):
    def __init__(self):
        super().__init__("Dog")
        print("Woof! I'm a dog!")
        self.happiness_multiplier = 1.5

class Cat(Animal):
    def __init__(self):
        super().__init__("Cat")
        print("Meow! I'm a cat!")
        self.happiness_multiplier = 1.2

# --- Execution ---

my_pet = Cat()
my_pet.play()

my_pet = Dog()
my_pet.play()