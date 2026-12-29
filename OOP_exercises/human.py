''' Create the following classes:
1. Head
2. Torso
3. Arm
4. Hand
5. Leg
6. Feet
7. Human
Class Human must connect all the classes logically through attributes '''

class Head:
    def __init__(self):
        pass


class Hand:
    def __init__(self):
        pass


class Arm:
    def __init__(self, hand):
        self.hand=hand


class Feet:
    def __init__(self):
            pass


class Leg:
    def __init__(self,feet):
        self.feet=feet


class Torso:
    def __init__(self,right_arm,left_arm):
        self.right_arm=right_arm        
        self.left_arm=left_arm

        
class Human:
    def __init__(self,head, torso, right_leg, left_leg):
        self.head=head
        self.torso=torso
        self.right_leg= right_leg
        self.left_leg=left_leg

    def announce_creation(self):
        print("A human has been created")


def main():
    head=Head()

    right_hand=Hand()
    right_arm=Arm(right_hand)

    left_hand=Hand()    
    left_arm=Arm(left_hand)

    torso=Torso(right_arm,left_arm)

    right_foot=Feet()
    right_leg=Leg(right_foot)

    left_foot=Feet()
    left_leg=Leg(left_foot)

    human=Human(head, torso, right_leg, left_leg)
    human.announce_creation()


if __name__=='__main__':
    main()







