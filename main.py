from laptop import Laptop
from arduino_kit import ArduinoKit

laptop1 = Laptop(1, "Dell Laptop")
arduino1 = ArduinoKit(2, "Arduino Starter Kit")
equipment_list = [laptop1, arduino1]
def find_equipment(search_name):
    for equipment in equipment_list:
        if equipment.get_name().lower() == search_name.lower():
            return equipment
search_name = input("Enter the name of the equipment to search: ")

if search_name == "":
    print("Please enter an equipment name.")

else:
    print("Searching for:", search_name)
    found_equipment = find_equipment(search_name)

    if found_equipment:
        print("Equipment found:", found_equipment.get_name())
    else:
        print("Equipment not found.")

found_equipment = find_equipment(search_name)
if found_equipment:
    print("Equipment found:", found_equipment.get_name())
else:
    print("Equipment not found.") 
    new_equipment_name = input("Enter the new equipment name: ")

if new_equipment_name == "":
    print("Equipment name cannot be empty.")
else:
    new_equipment_type = input("Enter equipment type (Laptop/Arduino): ")

    if new_equipment_type.lower() == "laptop":
        new_equipment = Laptop(3, new_equipment_name)
        equipment_list.append(new_equipment)

    elif new_equipment_type.lower() == "arduino":
        new_equipment = ArduinoKit(3, new_equipment_name)
        equipment_list.append(new_equipment)

    else:
        print("Invalid equipment type.")

    def view_equipment():
      if len(equipment_list) == 0:
          print("No equipment available.")
    def find_equipment_by_id(equipment_id):
        for equipment in equipment_list:
            if equipment.get_id() == equipment_id:
                return equipment
        return None

    def update_equipment(equipment_id, new_name):
        equipment = find_equipment_by_id(equipment_id)

        if equipment is None:
            print("Equipment not found.")
        else:
            equipment.name = new_name
            print("Equipment updated successfully.")

    def borrow_equipment(equipment_id):
        equipment = find_equipment_by_id(equipment_id)
  
        if equipment is None:
            print("Equipment not found.")
        elif equipment.borrowed:
            print("Equipment is already borrowed.")
        else:
            equipment.borrowed = True
            print("Equipment borrowed successfully.")

    def return_equipment(equipment_id):
        equipment = find_equipment_by_id(equipment_id)

        if equipment is None:
            print("Equipment not found.")
        elif not equipment.borrowed:
            print("Equipment is not borrowed.")
        else:
            equipment.borrowed = False
            print("Equipment returned successfully.")

            def show_menu():
                print("LAB EQUIPMENT LOANS")
                print("1. View Equipment")
                print("2. Search Equipment")
                print("3. Add Equipment ")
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
                        found_equipment = find_equipment(search_name)
                        if found_equipment:
                            print("Equipment found:", found_equipment.get_name())
                        else:
                            print("Equipment not found.")
                    elif choice == "3":
                        new_equipment_id = len(equipment_list) + 1,
                        new_equipment_name = input("Enter the new equipment name: ")
                        new_equipment_type = input("Enter equipment type (Laptop/Arduino): ")
                        if new_equipment_type.lower() == "laptop":
                            new_equipment = Laptop(new_equipment_id, new_equipment_name)
                            equipment_list.append(new_equipment)
                        elif new_equipment_type.lower() == "arduino":
                            new_equipment = ArduinoKit(new_equipment_id, new_equipment_name)
                            equipment_list.append(new_equipment)
                        else:
                            print("Invalid equipment type.")
                    elif choice == "4":
                        equipment_id = int(input("Enter the equipment ID to update: "))
                        new_name = input("Enter the new name for the equipment: ")
                        update_equipment(equipment_id, new_name)
                    elif choice == "5":
                        equipment_id = int(input("Enter the equipment ID to borrow: "))
                        borrow_equipment(equipment_id)
                    elif choice == "6":
                        equipment_id = int(input("Enter the equipment ID to return: "))
                        return_equipment(equipment_id)
                    elif choice == "7":
                        print("Exiting the program.")
                        break
                    else:
                        print("Invalid choice. Please try again.")

                

        

            
                