from re import search

from laptop import Laptop
from arduino_kit import ArduinoKit

laptop1 = Laptop(1, "Dell Laptop")
arduino1 = ArduinoKit(2, "Arduino Starter Kit")
equipment_list = [laptop1, arduino1]
def find_equipment(search_name):
    for equipment in equipment_list:
        if equipment.get_name().lower() == search_name.lower():
            return equipment


def view_equipment():
    print("\n--- Equipment List ---")
    if len(equipment_list) == 0:
        print("No equipment available.")
    else:
        for equipment in equipment_list:
            print(equipment.get_name())

def update_equipment(equipment_id, new_name):
    for equipment in equipment_list:
        if equipment.get_id() == equipment_id:
            equipment.name = new_name
            print("Equipment updated successfully.")
            return
    print("Equipment not found.")

def borrow_equipment(equipment_id):
    for equipment in equipment_list:
         if equipment.id == equipment_id:
            if equipment.borrowed == False:
                equipment.borrowed = True
                print("Equipment borrowed successfully.")
            else:
                print("Equipment is already borrowed.")
            return
    print("Equipment not found.")

def return_equipment(equipment_id):
    for equipment in equipment_list:
      if equipment.id == equipment_id:
        if equipment.borrowed == True:
            equipment.borrowed = False
            print("Equipment returned successfully.")
        else:
            print("Equipment is not borrowed.")
        return
print("Equipment not found.")

def show_menu():
        print("\n---LAB EQUIPMENT LOANS---")
        print("1. View Equipment")
        print("2. Search Equipment")
        print("3. Add Equipment")
        print("4. Update Equipment")
        print("5. Borrow Equipment")
        print("6. Return Equipment")
        print("7. Exit")

while True:
    show_menu()
    choice = input("Enter your choice (1-7): ")

    if choice == "1":
        view_equipment()

    elif choice == "2":
         search_name = input("Enter the name of the equipment to search: ")

         if search_name == "":
            print("Please enter an equipment name to search.")

         else:
             found_equipment = find_equipment(search_name)
             if found_equipment:
                    print("Equipment found:", found_equipment.get_name())
             else:
                print("Equipment not found.")

    elif choice == "3":
         new_equipment_id = len(equipment_list) + 1
         new_equipment_name = input("Enter the new equipment name: ")

         if new_equipment_name == "":
            print("Equipment name cannot be empty.")

         else:
            new_equipment_type = input("Enter the equipment type (Laptop/ArduinoKit): ")

            if new_equipment_type.lower() == "laptop":
                new_equipment = Laptop(new_equipment_id, new_equipment_name)
                equipment_list.append(new_equipment)
                print("Laptop added successfully.")

            elif new_equipment_type.lower() == "arduinokit":
                new_equipment = ArduinoKit(new_equipment_id, new_equipment_name)
                equipment_list.append(new_equipment)
                print("Arduino Kit added successfully.")

            else:
                print("Invalid equipment type.")

    elif choice == "4":
        try:
            equipment_id = int(input("Enter the equipment ID to update:"))
            new_name = input("Enter the new equipment name:")

            if new_name == "":
                print("Equipment name cannot be empty.")
            else:
                update_equipment(equipment_id, new_name)
        except ValueError:
            print("Please enter a valid number.")

    elif choice == "5":
        try:
            equipment_id = int(input("Enter the equipment ID to borrow:"))
            borrow_equipment(equipment_id)
        except ValueError:
            print("Please enter a valid number.")
    elif choice == "6":
        try:
            equipment_id = int(input("Enter the equipment ID to return:"))
            return_equipment(equipment_id)
        except ValueError:
            print("Please enter a valid number.")
    elif choice == "7":
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")
               

        

            

            


    
          



    


  