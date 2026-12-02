from datetime import datetime
class Equipment :
    def __init__(self, equipment_id, name):
        self.__id = equipment_id
        self.__name = name

        self.borrowed = False
        self.borrow_date = None
        self.available = True

    def get_name(self):
        return self.__name

    def set_name(self, new_name):
     self.__name = new_name

    def get_id(self):
            return self.__id

    def get_available(self):
            return self.available

    def set_available(self, status):
            self.available = status

    def display_info(self):
                print(f"Equipment ID: {self.get_id()}")
                print(f"Name: {self.get_name()}")
                print(f"Available: {self.get_available()}")

  




        


            
          
