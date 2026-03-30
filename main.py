'''Pythmon, by Donald Younger | github.com/donaldtyy
   A simple Python-based game inspired by the popular game, Pokemon.
'''
import random
import os
import subprocess# For Screen Clearing

def clear_screen():
   if os.name == 'nt':
      command = 'cls'
   else:
      command = 'clear'
   
   try:
      subprocess.run(command, shell=True, capture_output=True)
   except subprocess.CalledProcessError as e:
      print(f"Failed to clear screen: {e}")
   except FileNotFoundError:
      print(f"Command '{command}' not found. Cannot clear screen in this terminal")

class Trainer:
    def __init__(self, name):
       self.name = name
       self.pythmons = []

class Pythmon:
   def __init__(self, name, type, level):
      self.name = name
      self.type = type
      self.hp = 100
      self.level = level
      self.moves = []

# Reads Pythmon CSV file and creates Pythmon objects
# Pythmon CSV Logic: Name;Type;Level
pythmon_master_dict = {}
with open('pythmon.csv') as pythmon_list:
   for line in pythmon_list:
      pythmon, type, level  = line.strip().split(';')
      pythmon_master_dict[pythmon] = Pythmon(pythmon, type, level)

# Game Start
print("Welcome to the world of Pythmon!\nYou are now ready to begin your adventure!\n" \
"Your goal is to be the best Pythmon trainer\nin the world by beating the Elite Nine and the Champion!\n" \
"Traverse the wild to caputure Pythmon, and battle\nother Trainers at the Gym to prepare for the Gauntlet!\n")

trainer = Trainer(input("What is your name?\n"))
print(f"Hello, {trainer.name}!\n\nYou must now choose your first Pythmon!\n")

def choose_starter():
   pythmon_starter_choice = input("Choose your starter Pythmon: \n1. Charmander\n2. Squirtle\n3. Bulbasaur\n")
   if pythmon_starter_choice == "1":
      trainer.pythmons.append(pythmon_master_dict["Charmander"])
      print("You chose Charmander!")
      print("Charmander has been added to your team!")
   elif pythmon_starter_choice == "2":
       trainer.pythmons.append(pythmon_master_dict["Squirtle"])
       print("You chose Squirtle!")
       print("Squirtle has been added to your team!")
   elif pythmon_starter_choice =="3":
       trainer.pythmons.append(pythmon_master_dict["Bulbasaur"])
       print("You chose Bulbasaur!")
       print("Bulbasaur has been added to your team!")

   choose_starter_end = input('\nPress Enter to continue...')
   while choose_starter_end != '':
      if choose_starter_end == '':
         clear_screen()
      else:
         print("Invalid input. Please try again.")

choose_starter()

def main_menu():
   print('\nMAIN MENU\n---------')
   print('1. View Pythmon\n2. View Inventory\n3. Visit Store\n4. Traverse the Wild\n5. Visit Gym\n6. Challenge the Gauntlet\n7. Exit Game')
   trainer_choice = input('What would you like to do?\n')
   if trainer_choice == '1':
      view_pythmon()

def view_pythmon():
   print(f"\n__________________\n{trainer.name}'s Pythmon\n------------------")
   for index, pythmon in enumerate(trainer.pythmons):
      print(f'{index}: {pythmon.name} - Level {pythmon.level} | HP: {pythmon.hp}')

   print("------------------\n1. View Pythmon Summary\n2. Exit")
   view_pythmon_choice = input("What would you like to do?\n")
   if view_pythmon_choice == "1":
      pass
   elif view_pythmon_choice == "2":
      main_menu()

main_menu()
