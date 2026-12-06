from random import randint


class Maze:

    def __init__(self):
        """
        creates a 10x10 maze with cookies and obstacles
        placed at random positions
        """
        # todo: finish implementation
        return

    def get_rand_entry_pt(self):
        """
        generates a random entry point to the maze
        :return: list type; the x- and y-coordinates of a random
                 entry point to the maze
        """
        return [randint(0, 10), randint(0, 10)]

    def item_at(self, pos: list):
        """
        returns the item at the given position of the maze
        :param pos: list type; the x- and y-coordinates of the item to query
        :return: str type; the item
        """
        # todo: implement this method
        return

    def remove_item_at(self, pos: list):
        """
        removes and returns the item at the given position of the maze
        :param pos: list type; the x- and y-coordinates of the item to remove
        :return: str type; the item that was removed
        """
        # todo: implement this method
        return
