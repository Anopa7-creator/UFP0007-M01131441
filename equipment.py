class Equipment :
    def __init__(self, equipment_id, name):
        self.equipment_id = equipment_id
        self.name = name 
        self.borrowed = False
        self.available = True

    def get_name(self):
        return self.name

        def get_id(self):
            return self.equipment_id  

        def get_available(self):
            return self.available

        def set_available(self, status):
            self.available = status

            def display_info(self):
                print(f"Equipment ID: {self.equipment_id}")
                print(f"Name: {self.name}")
                print(f"Available: {self.available}")

            def get_name(self):
                return self.name

            equipment_name = laptop1.get_name()
            print ("Equipment name:", equipment_name)




        


            
          
