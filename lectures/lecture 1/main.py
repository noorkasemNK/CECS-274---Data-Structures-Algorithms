from Monster import Monster
from Trickster import Trickster
from Maze import Maze

if __name__ == '__main__':
    maze = Maze()

    monster1 = Monster("Florentius", maze.get_rand_entry_pt())
    monster2 = Monster("Skall", maze.get_rand_entry_pt())

    print('-' * 50)
    print("Original Monster object 1 state...")
    print(monster1)
    print()

    monster1.move('E')
    print('-' * 30)
    print("Position after moving East...")
    print(monster1)
    print()

    monster1.collect_cookie()
    monster1.collect_cookie()
    monster1.eat_cookie()
    print('-' * 30)
    print("Monster after collecting 2 cookies and eating 1 cookie:")
    print(monster1)
    print()

    print('-' * 50)
    print("Original Monster object 2 state...")
    print(monster2)
    print()

    monster2.move('N')
    monster2.move('N')
    monster2.move('W')
    print('-' * 30)
    print("Position after moving North + North + West:")
    print(monster2)
    print()

    print('-' * 50)
    print(f"Monster objects after {monster1.name} attacks {monster2.name} 5 times...")
    for i in range(5):
        monster1.attack(monster2)
    print(monster1)
    print()
    print(monster2)

    """ENTER THE TRICKSTERS...."""
    trix1 = Trickster(maze.get_rand_entry_pt())
    trix2 = Trickster(maze.get_rand_entry_pt())

    print()
    print('-' * 50)
    print("Original Trickster 1 object ...")
    print(trix1)
    print()

    trix1.move('S')
    trix1.move('E')
    trix1.collect_cookie()
    print('-' * 30)
    print("Trickster 1 after moving South + East...")
    print(trix1)
    print()

    print('-' * 50)
    print(f"{monster2.name} after {trix1.name} heals it 2 times...")
    print(f"\nBefore healing:\n{monster2}\n")
    for i in range(2):
        print(f"{trix1.name} healed {monster2.name} by {trix1.heal(monster2)} units.")
        print(f"{monster2.name} after healing:\n", monster2)
        print()
    print('-' * 50)
    print(f"{monster1.name} after {trix2.name} attacks it 10 times...")
    print("\nBefore attacks:\n", monster1)
    for i in range(10):
        trix2.attack(monster1)

    print("\nAfter attacks:\n", monster1)
