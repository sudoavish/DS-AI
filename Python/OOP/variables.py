class Dog:
    species = "Canis lupus"  # class variable — shared by ALL dogs

    def __init__(self, name):
        self.name = name        # instance variable — unique to each dog

d1 = Dog("Rex")
d2 = Dog("Buddy")

print(d1.species)  # "Canis lupus"
print(d2.species)  # "Canis lupus"  ← same object in memory

print(d1.name)     # "Rex"
print(d2.name)     # "Buddy"        ← different values

d1.species = "Mutant Dog"   # creates an instance variable on d1 only
print(d1.species)           # "Mutant Dog"
print(d2.species)           # "Canis lupus"  ← untouched
print(Dog.species)          # "Canis lupus"  ← untouched

print(d1.__dict__)   # {'name': 'Rex', 'species': 'Mutant Dog'}
print(d2.__dict__)   # {'name': 'Buddy'}   ← no species key!
print(Dog.__dict__)  # {'species': 'Canis lupus', '__init__': <function>, ...}