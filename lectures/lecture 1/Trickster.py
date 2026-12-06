from Monster import Monster
from random import randint


class Trickster(Monster):  # Python syntax for inheritance: Trickster is a subclass of Monster

    num_existing = 0  # this is a class variable

    def __init__(self, ini_pos: list):
        """
        creates a Trickster monster with name
        'Trickster' + the number of current tricksters
        :param ini_pos: list type; the initial position of this Trickster
        """
        Trickster.num_existing += 1
        num_digits = len(str(Trickster.num_existing))
        if num_digits == 1:
            trickster_id = f'00{Trickster.num_existing}'
        elif num_digits == 2:
            trickster_id = f'0{Trickster.num_existing}'
        else:
            trickster_id = str(Trickster.num_existing)

        # this line is calling the constructor from the Monster
        # parent class to initialize the name and initial position
        super().__init__(f'Trickster {trickster_id}', ini_pos)

    def heal(self, monster: Monster):
        """
        raises the energy level of the given monster
        by a random amount.
        :param monster: the monster to heal
        :return: int type; the amount of energy units
                 given by this trickster
        """
        amount = randint(1, 3)
        monster.modify_energy(amount)
        return amount
