class Menu:
  def __init__(self, name, items, start_time, end_time):
    self.name = name
    self.items = items
    self.start_time = start_time
    self.end_time = end_time

  def __str__(self):
    return f"{self.name} menu available from {self.start_time}am to {self.end_time}pm"

  def calculate_bill(self, purchased_items):
    total = 0
    for item in purchased_items:
      total += self.items[item]
    return total
brunch = Menu(
  "Brunch",
  {
    'pancakes': 7.50,
    'waffles': 9.00,
    'burger': 11.00,
    'home fries': 4.50,
    'coffee': 1.50,
    'espresso': 3.00,
    'tea': 1.00,
    'mimosa': 10.50,
    'orange juice': 3.50
  },
  11,
  4
)

early_bird = Menu(
  "Early Bird",
  {
    'salumeria plate': 8.00,
    'salad and breadsticks (serves 2, no refills)': 14.00,
    'pizza with quattro formaggi': 9.00,
    'duck ragu': 17.50,
    'mushroom ravioli (vegan)': 13.50,
    'coffee': 1.50,
    'espresso': 3.00,
  },
  3,
  6
)

dinner = Menu(
  "Dinner",
  {
    'crostini with eggplant caponata': 13.00,
    'caesar salad': 16.00,
    'pizza with quattro formaggi': 11.00,
    'duck ragu': 19.50,
    'mushroom ravioli (vegan)': 13.50,
    'coffee': 2.00,
    'espresso': 3.00,
  },
  5,
  11
)

kids = Menu(
  "Kids",
  {
    'chicken nuggets': 6.50,
    'fusilli with wild mushrooms': 12.00,
    'apple juice': 3.00
  },
  11,
  9
)
print(brunch)
print(brunch.calculate_bill(["pancakes", "home fries", "coffee"]))
print(early_bird.calculate_bill(["salumeria plate", "mushroom ravioli (vegan)"]))

class Franchise:
  def __init__(self, address, menus):
    self.address = address
    self.menus = menus

  def __str__(self):
    return self.address

  def available_menus(self, time):
    available = []

    for menu in self.menus:
      if menu.start_time < menu.end_time:
        if menu.start_time <= time <= menu.end_time:
          available.append(menu)
      else:
        if time >= menu.start_time or time <= menu.end_time:
          available.append(menu)

    return available
flagship_store = Franchise(
  "1232 West End Road",
  [brunch, early_bird, dinner, kids]
)

new_installment = Franchise(
  "12 East Mulberry Street",
  [brunch, early_bird, dinner, kids]
)


for menu in flagship_store.available_menus(12):
    print(menu)
for menu in flagship_store.available_menus(5):
    print(menu)

class Business:
  def __init__(self, name, franchises):
    self.name = name
    self.franchises = franchises
    basta_fazoolin = Business(
  "Basta Fazoolin' with my Heart",
  [flagship_store, new_installment]
)
    take_a_arepa = Business(
    "Take a' Arepa",
    [arepas_place]
  )

arepas_menu = Menu(
  "Take a' Arepa",
  {
    'arepa pabellon': 7.00,
    'pernil arepa': 8.50,
    'guayanes arepa': 8.00,
    'jamon arepa': 7.50
  },
  10,
  8
)
arepas_place = Franchise(
  "189 Fitzgerald Avenue",
  [arepas_menu]
)


