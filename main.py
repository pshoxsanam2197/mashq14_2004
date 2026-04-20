# 16-m
class Password:
    def __init__(self, password):
        self.password = password

    def check(self):
        if self.password < 6 :
            print("Zaif parol")
        else:
            print("Kuchli parol")


p1 = Password(12)
p1.check()

p2 = Password(3)
p2.check()
