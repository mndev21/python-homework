class Analyzer:
    def __init__(self):
        self.numbers = []

    def add_number(self, x):
        self.numbers.append(x)

    def even_count(self):
        return sum(1 for n in self.numbers if n % 2 == 0)

    def odd_count(self):
        return sum(1 for n in self.numbers if n % 2 != 0)

    def highest_number(self):
        return max(self.numbers) if self.numbers else None

    def save_to_file(self):
        with open("data.txt", "w") as f:
            f.write(str(self.numbers))

    def increasing_pairs(self):
        return sum(1 for i in range(1, len(self.numbers)) if self.numbers[i] > self.numbers[i - 1])

    def average(self):
        if not self.numbers:
            return None
        return sum(self.numbers) / len(self.numbers)

    def range_diff(self):
        if not self.numbers:
            return None
        return max(self.numbers) - min(self.numbers)