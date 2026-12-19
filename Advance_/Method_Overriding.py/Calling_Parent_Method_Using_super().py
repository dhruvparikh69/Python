class Employee:

    def work(self):
        print("Employee logged in")


class Developer(Employee):

    def work(self):

        super().work()

        print("Developer started coding")


dev = Developer()

dev.work()