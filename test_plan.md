# Lab Equipment Loans - Test Plan

This document records the tests carried out on the Lab Equipment program.


| Test No. | Test Description | Input | Expected Result | Actual Result | Pass/Fail |
|---|---|---|---|---|---|

| 1 | View all equipment | Select option 1 | All equipment should be displayed | To be completed | To be completed |Pass

| 2 | Search for existing equipment | Search for Dell Laptop | The equipment should be found | Dell Laptop was found correctly | Pass |

| 3 | Search for equipment that does not exist | Search for Projector | The program should display an equipment not found message | Equipment not found | Pass |

| 4 | Add new equipment | Add HP Laptop with a new ID | The new equipment should be added successfully | HP Laptop was added successfully | Pass |

| 5 | Add equipment with an empty name | Leave the equipment name blank | The program should reject the empty name | Equipment name cannot be empty | Pass |

| 6 | Update existing equipment | Enter an existing ID and a new name | The equipment name should be updated | Equipment name was updated successfully | Pass |

| 7 | Borrow available equipment | Enter the ID of available equipment | The equipment should be borrowed successfully | Equipment borrowed successfully | Pass |

| 8 | Borrow equipment already borrowed | Enter the ID of already borrowed equipment | The program should reject the second borrowing attempt | Equipment is already borrowed | Pass |

| 9 | Return borrowed equipment | Enter the ID of borrowed equipment | The equipment should be returned successfully | Equipment returned successfully | Pass |

| 10 | Enter invalid menu option | Enter 9 | The program should display an invalid choice message | Invalid choice. Please try again. | Pass |