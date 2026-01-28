class User:
    def init(self, name, email, password):
        self.name = name          
        self.email = email        
        self.__password = password  

    
    def set_password(self, new_password):
        self.__password = new_password

    
    def check_password(self, password_to_check):
        return self.__password == password_to_check

    def show_info(self):
        return f"Name: {self.name}, Email: {self.email}"


class Student(User):
    def init(self, name, email, password, level):
        super().init(name, email, password)
        self.level = level


    def show_info(self):
        return f"Student: {self.name}, Level: {self.level}, Email: {self.email}"


class Instructor(User):
    def init(self, name, email, password, course):
        super().init(name, email, password) 
        self.course = course


    def show_info(self):
        return f"Instructor: {self.name}, Course: {self.course}, Email: {self.email}"



s = Student("Ali", "ali@email.com", "1234", "Beginner")
i = Instructor("Mona", "mona@email.com", "abcd", "Machine Learning")

print(s.show_info())
print(i.show_info())
print(s.check_password("1234")) 
