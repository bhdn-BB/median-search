from abc import ABC, abstractmethod

class HeapBase(ABC):

    def __init__(self):
        self.array: list[int] = []

    @property
    def size(self):
        return len(self.array)

    @abstractmethod
    def min_heapify(self, parent): ...

    @abstractmethod
    def max_heapify(self, child): ...

    def pop(self) -> int | None:
        if self.array:
            root = self.array[0]
            last_leaf = self.array.pop()
            if self.array:
                self.array[0] = last_leaf
                self.min_heapify(0)
            return root
        else:
            return None

    def push(self, key) -> None:
        self.array.append(key)
        self.max_heapify(self.size - 1)

    def peek(self) -> int | None:
        if self.array:
            return self.array[0]
        else:
            return None


class MaxHeap(HeapBase):

    def min_heapify(self, parent):
        left = 2 * parent + 1
        right = 2 * parent + 2
        largest = parent
        if left < self.size and self.array[left] > self.array[largest]:
            largest = left
        if right < self.size and self.array[right] > self.array[largest]:
            largest = right
        if largest != parent:
            self.array[parent], self.array[largest] = self.array[largest], self.array[parent]
            self.min_heapify(largest)

    def max_heapify(self, child):
        parent = (child - 1) // 2
        if child > 0 and self.array[child] > self.array[parent]:
            self.array[child], self.array[parent] = self.array[parent],self.array[child]
            self.max_heapify(parent)


class MinHeap(HeapBase):

    def min_heapify(self, parent):
        left = 2 * parent + 1
        right = 2 * parent + 2
        smallest = parent
        if left < self.size and self.array[left] < self.array[smallest]:
            smallest = left
        if right < self.size and self.array[right] < self.array[smallest]:
            smallest = right
        if smallest != parent:
            self.array[parent], self.array[smallest] = self.array[smallest], self.array[parent]
            self.min_heapify(smallest)

    def max_heapify(self, child):
        parent = (child - 1) // 2
        if child > 0 and self.array[child] < self.array[parent]:
            self.array[child], self.array[parent] = self.array[parent],self.array[child]
            self.max_heapify(parent)


def median(array: list[int],) -> tuple[int | None] | tuple[int | None, int | None] | None:

    h_min, h_max = MinHeap(), MaxHeap()

    for x in array:
        if (peek := h_max.peek()) and x < peek:
            h_max.push(x)
        else:
            h_min.push(x)

        if h_max.size - h_min.size >= 2:
            if (max_root := h_max.pop()) is None:
                continue
            h_min.push(max_root)
        elif h_min.size - h_max.size >= 2:
            if (min_root := h_min.pop()) is None:
                continue
            h_max.push(min_root)

    if (len(array) - 1) % 2 == 0:
        larger_heap = h_min if h_min.size > h_max.size else h_max
        return (larger_heap.peek(),)
    else:
        return (h_max.peek(), h_min.peek())


if __name__ == "__main__":
    try:
        with open("input.txt", "r") as file:
            array = [int(i) for i in file.readlines()[1:]]
        file_out = open("output.txt", "w")

        for i in range(len(array)):
            current_array = array[: i + 1]
            current_median = median(current_array)
            assert current_median is not None

            file_out.write(" ".join([str(m) for m in current_median]) + "\n")
            print(current_array, *current_median)

        file_out.close()
    except FileNotFoundError as e:
        print(f"{e}")
    except:
        print("Щось пішло не так")