class Ingredient:
    def __init__(self, name, price, quantity, waste_factor=1.0):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.waste_factor = waste_factor
    
class Meal:
    def __init__(self, name, ingredients):
        self.name = name
        self.ingredients = ingredients

    def calculate_dish(self):
        total = 0

        print("Meal:", self.name)
        print("Ingredients:")

        for ingredient in self.ingredients:
            if ingredient.waste_factor > 1.0:
                ingredient_price = ingredient.price * ingredient.quantity * ingredient.waste_factor
                print(ingredient.name, "-", round(ingredient_price, 2), "kr. ", "(with waste)")
            else:
                ingredient_price = ingredient.price * ingredient.quantity
                print(ingredient.name, "-", round(ingredient_price, 2), "kr.", "(no waste)")
            
            total = total + ingredient_price
        print("Total cost for one plate:", round(total, 2), "kr.")

# One plate version of Crispy Pork Belly with Parsley Sauce
# Replace prices with Inco prices
# Format: Ingredient("name", price, quantity, waste_factor)
# Price is DKK per kg, except milk which is DKK per liter
# Quantity is for one plate

sliced_pork_belly = Ingredient("Sliced pork belly", 69.99, 0.200, 1.0)
potatoes = Ingredient("Potatoes", 15.00, 0.250, 1.1)
butter = Ingredient("Butter", 94.99, 0.0075, 1.0)
wheat_flour = Ingredient("Wheat flour", 13.99, 0.0045, 1.0)
milk = Ingredient("Milk", 13.99, 0.125, 1.0)
lemon = Ingredient("Lemon", 4.93, 0.023, 1.2)
parsley = Ingredient("Parsley", 49.99, 0.0075, 1.3)


ingredients = [sliced_pork_belly, potatoes, butter, wheat_flour, milk, lemon, parsley]

meal = Meal("Crispy Pork Belly with Parsley Sauce", ingredients)

meal.calculate_dish()