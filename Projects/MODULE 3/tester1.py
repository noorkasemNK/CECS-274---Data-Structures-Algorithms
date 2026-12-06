from SLLQueue import SLLQueue
from SLLStack import SLLStack
from DLList import DLList
from DLLDeque import DLLDeque
from MaxQueue import MaxQueue
import random


def test():
    """write your own tester in this function"""
    print("=" * 50)
    print("Testing MaxQueue...")
    print("=" * 50)

    # Test 1: Basic operations with random values
    print("\n--- Test 1: Random values ---")
    mq = MaxQueue()

    for i in range(6):
        value = random.randint(1, 20)
        mq.add(value)
        print(f"Added value: {value}")
        print(f"Max Queue: {mq}")
        print(f"Max value: {mq.max()}\n")

    while mq.size() > 0:
        r = mq.remove()
        print(f"Removed: {r}")
        print(f"MaxQueue: {mq}")
        if mq.size() > 0:
            print(f"Max value: {mq.max()}\n")

    # Test 2: Ascending order
    print("\n--- Test 2: Ascending order ---")
    mq2 = MaxQueue()
    for i in [1, 2, 3, 4, 5]:
        mq2.add(i)
        print(f"Added {i}, Max: {mq2.max()}")

    # Test 3: Descending order
    print("\n--- Test 3: Descending order ---")
    mq3 = MaxQueue()
    for i in [5, 4, 3, 2, 1]:
        mq3.add(i)
        print(f"Added {i}, Max: {mq3.max()}")

    # Test 4: All same values
    print("\n--- Test 4: All same values ---")
    mq4 = MaxQueue()
    for i in range(3):
        mq4.add(7)
        print(f"Added 7, Max: {mq4.max()}")

    # Test 5: Mix of operations
    print("\n--- Test 5: Mix of add and remove ---")
    mq5 = MaxQueue()
    operations = [
        ('add', 10), ('add', 5), ('add', 15),
        ('remove', None), ('add', 20), ('remove', None),
        ('add', 3), ('remove', None)
    ]

    for op, val in operations:
        if op == 'add':
            mq5.add(val)
            print(f"Added {val}, Queue: {mq5}, Max: {mq5.max()}")
        else:
            removed = mq5.remove()
            print(f"Removed {removed}, Queue: {mq5}", end="")
            if mq5.size() > 0:
                print(f", Max: {mq5.max()}")
            else:
                print(" (Queue empty)")

    # Test 6: Empty queue
    print("\n--- Test 6: Empty queue ---")
    mq6 = MaxQueue()
    print(f"Empty queue max: {mq6.max()}")

    print("\n" + "=" * 50)
    print("All tests completed!")
    print("=" * 50)


if __name__ == "__main__":
    test()