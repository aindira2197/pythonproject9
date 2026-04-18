class SetOperations:
    def __init__(self, list1, list2):
        self.list1 = list1
        self.list2 = list2

    def intersection(self):
        return list(set(self.list1) & set(self.list2))

    def union(self):
        return list(set(self.list1) | set(self.list2))

    def difference(self):
        return list(set(self.list1) - set(self.list2))

    def symmetric_difference(self):
        return list(set(self.list1) ^ set(self.list2))

    def print_results(self):
        print("Kesishma:", self.intersection())
        print("Birlashma:", self.union())
        print("Farq:", self.difference())
        print("Simmetrik farq:", self.symmetric_difference())

def main():
    list1 = [1, 2, 3, 4, 5]
    list2 = [4, 5, 6, 7, 8]
    operation = SetOperations(list1, list2)
    operation.print_results()

    list1 = [10, 20, 30, 40, 50]
    list2 = [20, 30, 40, 50, 60]
    operation = SetOperations(list1, list2)
    operation.print_results()

    list1 = ["a", "b", "c", "d"]
    list2 = ["c", "d", "e", "f"]
    operation = SetOperations(list1, list2)
    operation.print_results()

    list1 = [1.5, 2.5, 3.5, 4.5]
    list2 = [2.5, 3.5, 4.5, 5.5]
    operation = SetOperations(list1, list2)
    operation.print_results()

if __name__ == "__main__":
    main()