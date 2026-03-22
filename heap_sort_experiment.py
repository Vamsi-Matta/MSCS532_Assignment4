import time
import random


def adjust_heap(data, length, idx):
    largest = idx
    left = 2 * idx + 1
    right = 2 * idx + 2

    if left < length and data[left] > data[largest]:
        largest = left

    if right < length and data[right] > data[largest]:
        largest = right

    if largest != idx:
        data[idx], data[largest] = data[largest], data[idx]
        adjust_heap(data, length, largest)


def perform_heap_sort(values):
    arr = list(values)
    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):
        adjust_heap(arr, n, i)

    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        adjust_heap(arr, end, 0)

    return arr


def test_runtime():
    sizes = [1000, 3000, 7000]

    for size in sizes:
        dataset = [random.randint(1, 10000) for _ in range(size)]

        start = time.time()
        perform_heap_sort(dataset)
        end = time.time()

        print(f"Size {size} -> Time: {end - start:.5f} seconds")


if __name__ == "__main__":
    print("Heap Sorting Test")
    test_runtime()
