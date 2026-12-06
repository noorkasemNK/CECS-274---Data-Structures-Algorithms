from Monster import Monster
from Trickster import Trickster

class Theif(Monster):  # Python syntax for inheritance: Trickster is a subclass of Monster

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

    def steal_from(self, monster: Monster):
        successful = monster.lose_cookie()
        if successful:
            self.num_cookies += 1
        return successful
