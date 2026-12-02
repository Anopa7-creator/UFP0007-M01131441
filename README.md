# UFP0007-M01131441

# Option B -Lab Equipment Loans

# Project Description

This project will keep track of lab equipment that students borrow, such as laptops and Arduino kits.
 It will allow students or staff to lend and return items, and show which loans are overdue.

 # Main Features
 
 - View available lab equipments.
 - Borrow equipment.
 - Return equipment.
 - Search for equipments.
  

# +---------------------------+
|          Equipment           |
+---------------------------+
| -
Attributes:            | -equipmentID
  -equipmentName
  -equipmentAvailability      |
| 
Methods:
| -borrowEquipment()
  -returnEquipment()
  -displayDetails()             |
+---------------------------+               |
+---------------------------+
              ^  inherit
      +-------+--------+
      |                |
+---------------+  +---------------+
| Laptop |  | Arduino kits  |
+---------------+  +---------------+
|  Attributes:    |  | Attributes    |
+---------------+  +---------------+
| + Laptops()     |  | + kitComponenets()     |
+---------------+  +---------------+

# How to run the program

Step 1: Clone the GitHub repository.
Step 2: Open the folder in VS Code.
Step 3:Open the terminal in the folder
Step 4:Run python main.py.
Step 5:Follow the menu displayed on the screen. 
