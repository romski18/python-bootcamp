#Counter class
#attribute: count
#add, sub

class Counter:
    def __init__(self, count):
        self.count = count


    def add(self):
        self.count += 1

    def sub(self):
        self.count -= 1


counter = Counter(10)
counter.add()
counter.add()
counter.add()
counter.sub()
counter.sub()
print(counter.count)