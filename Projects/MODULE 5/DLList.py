from Interfaces import List


class DLList(List):
    class Node:
        def __init__(self, x):
            self.next = None
            self.prev = None
            self.x = x

    def __init__(self):
        """
        constructor; initializes an DLList object
        """
        self.dummy = DLList.Node("")
        self.dummy.next = self.dummy
        self.dummy.prev = self.dummy
        self.n = 0

    def _get_node(self, i: int) -> Node:
        """
        helper method; returns the Node at index i of the list
        :param i: int type; the index of interest
        :return: the Node object at index i
        :raises: IndexError if i < 0 or i > n
        """
        if i < 0 or i >= self.n:
            raise IndexError("Index out of bound")

        if i < self.n / 2:
            current = self.dummy.next
            for _ in range(i):
                current  = current.next
            return current
        else:
            current = self.dummy.prev
            for _ in range(self.n - 1 - i):
                current = current.prev
            return current

    def get(self, i):
        """
        returns the element at index i of the list
        :param i: int type; the index of interest
        :return: object type; the element at index i
        :raises: IndexError if i < 0 or i >= n where n is the number of elements in the list
        """
        if i < 0 or i >= self.n:
            raise IndexError("Index out of bounds")

        if i < self.n / 2:
            current_node = self.dummy.next

            for _ in range(i):
                current_node = current_node.next
        else:
            current_node = self.dummy.prev
            for _ in range(self.n -1 -i):
                current_node = current_node.prev

        return current_node.x


    def set(self, i: int, x):
        """
        overwrites the element at index i with new element x
        :param i: int type; the index that will be overwritten
        :param x: object type; the new element
        :return: the old element that was replaced
        :raises: IndexError if i < 0 or i >= n where n is the number of elements in the list
        """
        if i < 0 or i >= self.n:
            raise IndexError("Index out of bounds")

        node_to_update = self._get_node(i)
        old_element = node_to_update.x
        node_to_update.x = x
        return old_element

    def _add_before(self, w: Node, x):
        """
        helper method; inserts a new node with data x before node w
        :param w: Node type; the node that will come after the newly inserted Node
        :param x: object type; the new element to add
        """
        new_node = self.Node(x)
        new_node.prev = w.prev
        new_node.next = w
        w.prev.next = new_node
        w.prev = new_node
        self.n +=1
        return new_node

    def add(self, i: int, x):
        """
        inserts new element x to the list at index i
        :param i: int type; the index of insertion
        :param x: object type; the new element
        :raises: IndexError if i < 0 or i > n where n is the number of elements in the list
        """
        if i < 0 or i > self.n:
           raise IndexError("Index out of bounds")



        if i < self.n / 2:
            p = self.dummy.next
            for _ in range(i):
                p = p.next
        else:
            p = self.dummy
            for _ in range(self.n -1):
                p = p.prev



        self._add_before(p,x)

    def _remove(self, w: Node):
        """
        helper method; removes the given Node and returns its data
        :param w: Node type; the Node that must be eliminated from the list
        :return: object type; returns the data stored in the Node
        """
        data = w.x

        if w.prev is not None:
            w.prev.next = w.next
        else:
            pass

        if w.next is not None:
            w.next.prev = w.prev
        else:
            pass

        w.next = None
        w.prev = None

        return data

    def remove(self, i: int):
        """
        removes the element at index i of the list and returns it
        :param i: int type; the index of the element to remove
        :return: object type; the element that was removed from the list
        :raises: IndexError if i < 0 or i >=n where n is the number of elements in the list
        """
        if i < 0 or i >= self.n:
            raise IndexError("Index out of bounds")

        node_to_remove = self._get_node(i)
        removed_value = node_to_remove.x

        node_to_remove.prev.next = node_to_remove.next
        node_to_remove.next.prev = node_to_remove.prev


        self.n -= 1
        return removed_value




    def size(self):
        """
        returns the number of elements in the list
        :returns: int type;
        """
        return self.n

    def index_of(self, x):
        """
        returns the list index of element x if exists in the list
        or None, otherwise.
        :param x: object type;
        :return: int type; the index of x in the list; None if x is not in the list
        """
        current_node = self.dummy.next
        index = 0
        while current_node is not self.dummy:
            if current_node.x == x:
                return index
            current_node = current_node.next
            index += 1
        return None

    def append(self, x):
        """
        appends the given element to the end of the list
        :param x: object type; the new element to be added to the end
        """
        self.add(self.n, x)

    def __str__(self):
        s = "["
        u = self.dummy.next

        i = 0
        while u is not self.dummy:
            s += "%r" % u.x
            u = u.next
            i += 1
            if i < self.n:
                s += ","
        return s + "]"

    def __iter__(self):
        self.iterator = self.dummy.next
        return self

    def __next__(self):
        if self.iterator != self.dummy:
            x = self.iterator.x
            self.iterator = self.iterator.next
        else:
            raise StopIteration()
        return x

