import datetime
from datetime import datetime, timedelta
from re import search
import csv

from laptop import Laptop
from arduino_kit import ArduinoKit

laptop1 = Laptop(1, "Dell Laptop")
arduino1 = ArduinoKit(2, "Arduino Starter Kit")
equipment_list = [laptop1, arduino1]

# Saves equipment information into the CSV file 
def save_equipment(): 
    file = open("equipment_data.csv", "w", newline="")
    writer = csv.writer(file)

    for equipment in equipment_list:
        if equipment.borrow_date != None:
            borrow_date = equipment.borrow_date.isoformat()
        else:
            borrow_date = ""

        writer.writerow([
            equipment.get_id(),
            equipment.get_name(),
            equipment.borrowed,
            borrow_date
        ])

    file.close()
# Loads saved equipment information when the program starts.
def load_equipment():
    loaded_equipment = []

    try:
        file = open("equipment_data.csv", "r")
        reader = csv.reader(file)

        for data in reader:
            if len(data) < 3:
                continue

            equipment_id = int(data[0])
            name = data[1]
            borrowed = data[2]

            if "laptop" in name.lower():
                equipment = Laptop(equipment_id, name)
            else:
                equipment = ArduinoKit(equipment_id, name)

            equipment.borrowed = borrowed == "True"
            equipment.set_available(not equipment.borrowed)

            if len(data) > 3 and data[3] != "":
                equipment.borrow_date = datetime.fromisoformat(data[3])

            loaded_equipment.append(equipment)

        file.close()

        if len(loaded_equipment) > 0:
            equipment_list.clear()

            for equipment in loaded_equipment:
                equipment_list.append(equipment)

    except FileNotFoundError:
        print("Equipment file not found. Using default equipment.")




    
# Searches for equipment using its name
def find_equipment(search_name):
    for equipment in equipment_list:
        if equipment.get_name().lower() == search_name.lower():
            return equipment

# Displays the list of available equipment
def view_equipment():
    print("\n--- Equipment List ---")
    if len(equipment_list) == 0:
        print("No equipment available.")
    else:
        for equipment in equipment_list:
            print(equipment.get_name())

# Updates the name of existing equipment 
def update_equipment(equipment_id, new_name):
    for equipment in equipment_list:
        if equipment.get_id() == equipment_id:
            equipment.set_name(new_name)
            save_equipment()
            print("Equipment updated successfully.")
            return
    print("Equipment not found.")

# Allows users to borrow equipment 
def borrow_equipment(equipment_id):
    for equipment in equipment_list:
         if equipment.get_id() == equipment_id:
            if equipment.get_available() == True:
                equipment.set_available(False)
                equipment.borrowed = True
                print(equipment.borrowed)
                if equipment.get_available() == False:
                    equipment.borrow_date = datetime.now()
                save_equipment()
                print("Equipment borrowed successfully.")
            else:
                print("Equipment is already borrowed.")
            return
    print("Equipment not found.")

# Allows users to return borrowed equipment
def return_equipment(equipment_id):
    for equipment in equipment_list:
      if equipment.get_id() == equipment_id:
         if equipment.get_available() == False:
            equipment.set_available(True)
            equipment.borrowed = False
            equipment.borrow_date = None
            save_equipment()
            print("Equipment returned successfully.")
         else:
            print("Equipment is not borrowed.")
            return
    print("Equipment not found.")

# Checks for overdue equipment and displays the overdue status
def check_overdue():
    for equipment in equipment_list:
        print("Equipment:", equipment.get_name())
        print("Borrowed:", equipment.borrowed)
        print("Borrow date:", equipment.borrow_date)

        if equipment.borrowed == True and equipment.borrow_date != None:
            days_borrowed = (datetime.now() - equipment.borrow_date).days
            print("Days borrowed:", days_borrowed)

            if days_borrowed > 7:
                print(equipment.get_name(), "is overdue.")

def check_overdue():
    for equipment in equipment_list:
        if equipment.borrowed == True and equipment.borrow_date != None:
            days_borrowed = (datetime.now() - equipment.borrow_date).days
            if days_borrowed > 7:
                print(equipment.get_name(), "is overdue.")

# Displays the main menu for the equipment loan system
def show_menu():
        print("\n---LAB EQUIPMENT LOANS---")
        print("1. View Equipment")
        print("2. Search Equipment")
        print("3. Add Equipment")
        print("4. Update Equipment")
        print("5. Borrow Equipment")
        print("6. Return Equipment")
        print("7. Check Overdue Equipment")
        print("8. Exit")

    # Loads equipment before displaying the menu
load_equipment()

while True:
    show_menu()
    choice = input("Enter your choice (1-8): ")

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
                save_equipment()
                print("Laptop added successfully.")

            elif new_equipment_type.lower() == "arduinokit":
                new_equipment = ArduinoKit(new_equipment_id, new_equipment_name)
                equipment_list.append(new_equipment)
                save_equipment()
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
             check_overdue()
        
    elif choice == "8":
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")
               

        

            

            


    
          



    


  