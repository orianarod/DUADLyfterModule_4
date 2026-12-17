#Create a class bus with:
# A max_passengers attribute.
# A method to add passengers one by one (It must accept as parameter an instance of the class Person reviewed in the lesson)
# The method must only add passengers if the bus is not at it max. Otherwise, it should display a message advising that the bus is full.
# A method to remove passengers one by one (in any order)
from person import Person
import random

class Bus():
    def __init__(self, max_passengers):
        self.max_passengers=max_passengers
        self.passengers=[]

    def add_passenger(self, person):

        if len(self.passengers)<self.max_passengers:
            self.passengers.append(person)
        else:
            print("Bus is full. It can't fit anymore passengers.")

    def remove_passenger(self):

        if len(self.passengers)==0:
            print("Bus is already empty. Nobody got off.")
        else:
            passenger=self.passengers.pop(random.randint(0,len(self.passengers)-1))
            print(f'{passenger.name} stepped down from the bus.')

def menu(bus):
    print(f"Bus capacity is {bus.max_passengers}.")
    print(f"There are {len(bus.passengers)} passengers in the bus")
    print("Would you like to: ")
    print(" 1 add a passenger.")
    print(" 2 remove a passenger.")
    print(" 3 exit ")

    try:
        option = int(input("Select and option: ").strip())

        if option not in [1,2,3]:
            raise ValueError("Invalid input")

        match option:
            case 1:
                passenger=Person(input("Who's getting on the bus?: "))
                bus.add_passenger(passenger)
                print("")

            case 2:
                    bus.remove_passenger()

            case 3:
                exit()

        input("...")

    except ValueError as error:
        print("Answer must be 1, 2 or 3")
        raise ValueError

    

def main():
    my_bus=Bus(10)

    while True:
        try:
            menu(my_bus)

        except ValueError as error:
            print(error)

if __name__=="__main__":
    main()