
class Monster:

    def __init__(self, name: str, ini_pos: list):
        """
        creates a monster object with the given name
        and places it at a randomly selected entry point
        of the given maze
        :param name: str type; the user-given name of this monster
        :param ini_pos: list type; the initial position of the monster
                        the first element represents the x-coordinate,
                        the second element represents the y-coordinate
        """
        self.name = name
        self.num_cookies = 0
        self.energy_level = 10
        self.position = ini_pos
        return

    def move(self, dir: str):
        """
        moves this monster one unit in the specified direction of the given maze.
        :param dir: str type; one of the four cardinal directions
        :return: list type; the new location of this monster after it has moved
        """
        if dir == 'N':
            self.position[1] += 1
        elif dir == 'E':
            self.position[0] += 1
        elif dir == 'S':
            self.position[1] -= 1
        elif dir == 'W':
            self.position[0] -= 1
        else:
            raise ValueError("Invalid cardinal direction given.")
        return self.position

    def collect_cookie(self):
        """
        increments the number of cookies that this monster
        has collected by 1
        :return: int type; the total number of cookies this monster has collected
        """
        self.num_cookies += 1
        return self.num_cookies

    def attack(self, other_monster: 'Monster'):
        """
        attacks the given monster if this monster still has energy.
        If this monster successfully attacks the other monster, then
        the other monster loses 1 unit of energy
        :param other_monster: Monster type; the other monster object
        :return: boolean type; True if this monster successfully attacked
                 the other monster; False otherwise.
        """
        if self.energy_level > 0:
            other_monster.modify_energy(-1)
            return True
        return False

    def modify_energy(self, amount: int):
        """
        modifies the energy level of this monster by the given amount
        if the amount is a positive integer, the energy increases by the given
        amount of units; if the amount is negative, the energy decreases.
        if the amount is zero, the energy level is unaffected.
        :param amount: int type; the number of units to increment or decrement
        :return: int type; the new energy level of this monster
        """
        self.energy_level += amount
        return self.energy_level

    def eat_cookie(self):
        """
        if this monster has cookies left, decrements the number of cookies
        by 1 and increases the energy level of this monster by 1.
        :return: True if the monster was able to eat a cookie; False otherwise
        """
        if self.num_cookies > 0:
            self.num_cookies -= 1
            self.energy_level += 1
            return True
        return False

    def __str__(self):
        """
        returns the string representation of this object; including
        monster name, energy level, and number of cookies.
        :return: str type;
        """
        return f"Name: {self.name}\nEnergy: {self.energy_level}\nCookies: {self.num_cookies}\nLocation: {self.position[0], self.position[1]}"

    def lose_cookie(self):
        """reduces the amount of cookies by 1"""
        if self.num_cookies > 0:
            self.num_cookies -= 1
            return True
        return False
