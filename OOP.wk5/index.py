class Superhero:
    def __init__(self, name, superpower, age, secret_identity):
        self.name = name
        self.age = age
        self.superpower = superpower
        self._secret_identity = secret_identity  # private attribute
        self._is_transformed = False  # Encapsulated attribute
        self.energy_level = 100  # Adding energy level attribute

    def use_superpower(self, power_name):
        if power_name in self.superpower:
            if self._is_transformed:
                return f"{self.name} uses {power_name}!"
            return f"{self.name} needs to transform first!"
        else:
            return f"{self.name} does not have the superpower: {power_name}"

    def transform(self):
        """Transforms the superhero to their superhero form."""
        if not self._is_transformed:
            self._is_transformed = True
            return f"{self.name} has transformed!"
        else:
            return f"{self.name} is already transformed."

    def rest(self, hours=1):
        """Recovers the superhero's energy."""
        energy_recovered = hours * 20
        self.energy_level = min(100, self.energy_level + energy_recovered)
        return f"{self.name} has rested for {hours} hours and recovered {energy_recovered} energy."

    def reveal_secret_identity(self):
        """Method to reveal the secret identity (encapsulation example)"""
        return f"{self.name}'s secret identity is {self._secret_identity}"

    def set_secret_identity(self, new_identity):
        """Method to change secret identity with validation"""
        if len(new_identity) > 2:
            self._secret_identity = new_identity
            return f"Secret identity updated to {new_identity}"
        return "Invalid identity name"


# Inheritance example - Creating a specific type of superhero
class Avenger(Superhero):
    def __init__(self, name, superpower, age, secret_identity, weapon):
        super().__init__(name, superpower, age, secret_identity)
        self.weapon = weapon  # Additional attribute specific to Avengers

    def use_weapon(self):
        """Special method for Avengers"""
        return f"{self.name} uses their {self.weapon}!"

    # Overriding the use_superpower method (polymorphism)
    def use_superpower(self, power_name):
        if self._is_transformed:
            return f"{self.name} uses {power_name} with style!"
        return f"{self.name} needs to transform first to use {power_name}!"


# Activity 2: Polymorphism Challenge with Animals
class Animal:
    def __init__(self, name):
        self.name = name
    
    def move(self):
        pass


class Bird(Animal):
    def move(self):
        return f"{self.name} is flying! 🦅"


class Fish(Animal):
    def move(self):
        return f"{self.name} is swimming! 🐠"


class Cheetah(Animal):
    def move(self):
        return f"{self.name} is running! 🐆"


# Demonstration
if __name__ == "__main__":
    print("=== SUPERHERO DEMONSTRATION ===")
    
    # Create a regular superhero
    superman = Superhero("Superman", ["flight", "x-ray vision", "super strength"], 35, "Clark Kent")
    print(superman.transform())
    print(superman.use_superpower("flight"))
    print(superman.rest(2))
    print(superman.reveal_secret_identity())
    
    print("\n")
    
    # Create an Avenger (inherited class)
    iron_man = Avenger("Iron Man", ["tech genius", "repulsor beams"], 45, "Tony Stark", "Arc Reactor")
    print(iron_man.transform())
    print(iron_man.use_superpower("repulsor beams"))
    print(iron_man.use_weapon())
    print(iron_man.set_secret_identity("Tony Stark"))
    
    print("\n=== POLYMORPHISM DEMONSTRATION ===")
    
    # Create different animals
    animals = [
        Bird("Eagle"),
        Fish("Goldfish"),
        Cheetah("Chester")
    ]
    
    # Demonstrate polymorphism - same method, different behaviors
    for animal in animals:
        print(animal.move())