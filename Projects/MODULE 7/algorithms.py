import random
from Interfaces import List


def linear_search(a: List, x: object):
    """
    uses the linear search algorithm to return the index of the given
    element if it is found in the given list; otherwise returns None.
    :param a: List subclass type; an object from a class that implements the List interface
    :param x: object type; the object to search for
    """
    for i in range(a.size()):
        if a.get(i) ==x :
            return i
    return None


def binary_search(a: List, x : object):
    """
    uses the binary search algorithm to return the index of the given
    element if it is found in the given SORTED list; otherwise returns None.
    :param a: List subclass type; an object from a class that implements the List interface
    :param x: object type; the object to search for
    """
    left =0
    right =a.size() -1
    while left <= right:
        m = (left+right) //2
        mVal = a.get(m)
        if mVal ==x:
            return m
        elif mVal < x:
            left =m + 1
        else:
            right = m -1
    return None


def _merge(a0: List, a1: List, a: List):
    """
    helper function to merge_sort(); merges list a0 and a1 into
    sorted list a
    """
    i0 = 0
    i1 =0
    for i in range(a.size()):
        if i0 == a0.size():
            a.set(i, a1.get(i1))
            i1 += 1
        elif i1 == a1.size():
            a.set(i, a0.get(i0))
            i0 +=1
        elif a0.get(i0) < a1.get(i1):
            a.set(i, a0.get(i0))
            i0 +=1
        else:
            a.set(i, a1.get(i1))
            i1+=1



def merge_sort(a: List):
    """
    sorts the given list using the merge sort algorithm
    :param a: List subclass type; an object from a class that implements the List interface
    """
    n = a.size()
    if n<= 1:
        return
    m = n //2


    a0 = type(a)()
    a1 = type(a)()
    for i in range(m):
        a0.append(a.get(i))
    for i in range(m, n):
        a1.append(a.get(i))

    merge_sort(a0)
    merge_sort(a1)
    _merge(a0, a1, a)


def _partition_f(a :List, start: int, end: int):
    """
    helper function to _quick_sort_f(); partitions a sublist of the given list
    using the first element of the sublist as pivot. The elements of the sublist
    are arranged into two groups: the first group consists of elements
    that are less than or equal to the pivot. The second group is
    a group of elements that are greater than the pivot.  By the end of the
    partitioning process, the pivot is placed in its correct, sorted order,
    elements in the first group appear to the left of the sorted pivot, and
    elements in the second group appear to the right of the sorted pivot.
    :param a: List subclass type; an object from a class that implements the List interface
    :param start: int type; the index of the first element in the sublist that will be partitioned
    :param end: int type; the index of the last element in the sublist that will be partitioned
    :return: int type; the final index of the pivot element
    """
    pivot = a.get(start)
    i = start +1
    j = end

    while i <= j:
        while i <= j and a.get(i) <= pivot:
            i+=1
        while i<= j and a.get(j) > pivot:
                j -=1
        if i < j:
                temp = a.get(i)
                a.set(i, a.get(j))
                a.set(j, temp)
    temp = a.get(start)
    a.set(start, a.get(j))
    a.set(j, temp)

    return j



def _partition_r(a : List, start, end):
    """
    helper method to _quick_sort_r(); partitions a sublist of the given list
    using a random element in the sublist as pivot. The elements of the sublist
    are arranged into two groups: the first group consists of elements
    that are less than or equal to the pivot. The second group is
    a group of elements that are greater than the pivot.  By the end of the
    partitioning process, the pivot is placed in its correct, sorted order,
    elements in the first group appear to the left of the sorted pivot, and
    elements in the second group appear to the right of the sorted pivot.
    :param a: List subclass type; an object from a class that implements the List interface
    :param start: int type; the index of the first element in the sublist that will be partitioned
    :param end: int type; the index of the last element in the sublist that will be partitioned
    :return: int type; the final index of the pivot element
    """
    random_idx = random.randint(start, end)
    temp = a.get(start)
    a.set(start, a.get(random_idx))
    a.set(random_idx, temp)
    return _partition_f(a, start, end)


def _quick_sort_f(a: List, start, end):
    """
    helper method to quick_sort(); uses quick-sort with first-element pivot
    to sort a sublist of the given list.
    :param a: List subclass type; an object from a class that implements the List interface
    :param start: int type; the index of the first element in the sublist
    :param end: int type; the index of the last element in the sublist
    """
    if start < end:
        pivot_idx = _partition_f(a,start, end)
        _quick_sort_f(a, start, pivot_idx-1)
        _quick_sort_f(a, pivot_idx + 1, end)



def _quick_sort_r(a: List, start, end):
    """
    helper method to quick_sort(); uses quick-sort with random-element pivot
    to sort a sublist of the given list.
    :param a: List subclass type; an object from a class that implements the List interface
    :param start: int type; the index of the first element in the sublist
    :param end: int type; the index of the last element in the sublist
    """
    if start < end:
        pivot_idx = _partition_r(a, start, end)
        _quick_sort_r(a, start, pivot_idx -1)
        _quick_sort_r(a, pivot_idx +1, end)


def quick_sort(a: List, p=True):
    """
    sorts the given List using the quick sort algorithm.
    :param a: List subclass type; an object from a class that
    implements the List interface
    :param p: boolean type; if True, the quick-sort algorithm uses a
              randomly chosen element from a as pivot.
              Otherwise, uses the first element as pivot.
    """
    if p:
        _quick_sort_r(a, 0, a.size() - 1)
    else:
        _quick_sort_f(a, 0, a.size() - 1)


