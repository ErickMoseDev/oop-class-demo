# aggregate relationships - one object containing references to another object that has it's own lifecycle
# composition - objects that are dependant of one another to exist
#               (humans and hearts, CPU and Computer, car & engine, bike & wheels, CAR AND WHEELS)


class GroceryItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Shopper:
    def __init__(self, name):
        self.name = name
        self.grocery_items = []


julius = Shopper("Julius")

item1 = GroceryItem("Onions", 10)
item2 = GroceryItem("Tomato", 5)
item3 = GroceryItem("Garlic", 15)
item4 = GroceryItem("Kales", 20)

# add grocery items
julius.grocery_items.append(item1)
julius.grocery_items.append(item2)
julius.grocery_items.append(item3)
julius.grocery_items.append(item4)

items = [item.name for item in julius.grocery_items]
print(items)


class Car:
    def __init__(self, engine):
        self.engine = engine


class Engine:
    def __init__(self, cylinders, fuelType):
        self.cylinders = cylinders
        self.fuelType = fuelType


# aggregation relationship
engine1 = Engine(5, "Diesel")
engine2 = Engine(2, "Petrol")
engine3 = Engine(4, "LPG")

car1 = Car(engine1)

# Library-Book - aggregate relationship


class Library:
    def __init__(self, name, capacity):
        self.name = name
        self.capacity = capacity
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def catalogue(self):
        return [book.name for book in self.books]


class Book:
    def __init__(self, name, authour, genre):
        self.name = name
        self.author = authour
        self.genre = genre


# books
book1 = Book("The Alchemist", "Nicole Kibe", "Psycological Thriller")
book2 = Book("Fathers of Nations", "Lewis Wanjohi", "Politics")
book3 = Book("Atomic Habits", "James Clear", "Self-Help")
book4 = Book("$100m offers", "Faisal Zaid", "Self-Help")
book5 = Book("Pride and Prejudice", "Dominic Seenoi", "Romance Novel")
book6 = Book("Diary of a CEO", "Joyce Njogu", "Business")
book7 = Book("Rich Dad Poor Dad", "Michelle Nyagaka", "Finance")

# Library
knls = Library("Kenya National Library Service - Nairobi", 500)

# actions

knls.add_book(book1)
knls.add_book(book2)
knls.add_book(book3)
knls.add_book(book4)
knls.add_book(book5)
knls.add_book(book6)
knls.add_book(book7)


# catalogue
print(knls.catalogue())
