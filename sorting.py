import random


class Sorter:
    def sort(self, A):
        """
            Sort a list A in increasing order.
            Important: Always return a *copy* of the input list A, do *not* change the list A

            return: The sorted list A
        """
        raise NotImplementedError


class Bubblesort(Sorter):
    """
        Implements BUBBLESORT as discussed in the lecture
    """
    name = "BUBBLESORT"

    def sort(self, A):
        A = list(A)
        for i in range(A):
            swapped = False
            for j in range(len(A)-1, i, -1):
                if A[j] > A[j+1]:
                    A[j], A[j+1] = A[j+1], A[j]
                    swapped = True
            if not swapped:
                break
        return A


class Quicksort(Sorter):
    """
        Implements QUICKSORT as discussed in the lecture
    """
    name = "QUICKSORT"

    def sort(self, A):
        A = list(A)
        if len(A) < 1:
            return A
        pivot = A[0]
        left = [x for x in A[1:] if x < pivot]
        right = [x for x in A[1:] if x >= pivot]
        return self.sort(left) + [pivot] + self.sort(right)
        return A


class Mergesort(Sorter):
    """
        Implements MERGESORT as discussed in the lecture
        Tipp: Moeglicherweise eine Hilfs-methode merge(self, links, rechts) implementieren
    """
    name = "MERGESORT"

    def sort(self, A):
        A = list(A)
        def merge(l, m, r):
            n1 = m - l + 1
            n2 = r - m

            L = [0] * n1
            R = [0] * n2

            for i in range(n1):
                L[i] = A[l + i]
                for j in range(n2):
                    R[j] = A[m + 1 + j]

            i = j = 0
            k = l

            while i < n1 and j < n2:
                if L[i] < R[j]:
                    A[k] = L[i]
                    i += 1
                else:
                    A[k] = R[j]
                    j += 1
                k += 1

            while i < n1:
                A[k] = L[i]
                i += 1
                k += 1
            while j < n2:
                A[k] = R[j]
                j += 1
                k += 1


        return A


if __name__ == "__main__":
    for s in [Bubblesort(), Quicksort(), Mergesort()]:
        a = [random.randint(0, 100) for i in range(10)]
        # Test ob euer Sortierverfahren das gleiche zurueckgibt wie die Python Implementation
        assert s.sort(a) == sorted(a), \
            "List is not propertly sorted. " + s.name + " returned: " + str(s.sort(a)) + " but we expected: " + str(
                sorted(a))

print("Well done! Now go and read: https://en.wikipedia.org/wiki/Timsort to see how Python does it.")