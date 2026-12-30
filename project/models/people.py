class People:
    def __init__(self, name, family, phone_number):
        self.name = name
        self.family = family
        self.phone_number = phone_number

    def set_info(self,new_name,new_family):
        old_name=self.name
        self.name=new_name
        self.family=new_family
        print(f"از {old_name} به {new_name} تغییر کرد.")

    def show_people(self):
        return f"name: {self.name}\nfamily: {self.family}\nphone_number: {self.phone_number}"
