class Job:
    def __init__(self, name, weight, arrival, deadline):
        self.name = name
        self.weight = weight
        self.arrival = arrival
        self.deadline = deadline

    def __str__(self):
        return f"{self.name} (Priority: {self.weight})"


class TaskHeap:
    def __init__(self):
        self.data = []

    def add_job(self, job):
        self.data.append(job)
        self._move_up(len(self.data) - 1)

    def pop_highest(self):
        if not self.data:
            return None

        self._swap(0, len(self.data) - 1)
        top = self.data.pop()
        self._move_down(0)
        return top

    def _move_up(self, idx):
        while idx > 0:
            parent = (idx - 1) // 2
            if self.data[idx].weight > self.data[parent].weight:
                self._swap(idx, parent)
                idx = parent
            else:
                break

    def _move_down(self, idx):
        size = len(self.data)
        while True:
            left = 2 * idx + 1
            right = 2 * idx + 2
            largest = idx

            if left < size and self.data[left].weight > self.data[largest].weight:
                largest = left

            if right < size and self.data[right].weight > self.data[largest].weight:
                largest = right

            if largest != idx:
                self._swap(idx, largest)
                idx = largest
            else:
                break

    def _swap(self, i, j):
        self.data[i], self.data[j] = self.data[j], self.data[i]


def demo():
    system = TaskHeap()

    jobs = [
        Job("A1", 3, 1, 5),
        Job("B2", 10, 2, 6),
        Job("C3", 6, 3, 8),
        Job("D4", 1, 4, 10),
        Job("E5", 8, 5, 7)
    ]

    for job in jobs:
        system.add_job(job)

    print("Execution Order:")
    while True:
        job = system.pop_highest()
        if not job:
            break
        print(job)


if __name__ == "__main__":
    demo()
