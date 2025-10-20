class Stack:

    def __init__(self):
        self.objects = []

    def is_empty(self):
        if len(self.objects) == 0:
            return True
        else:
            return False

    def push(self, item):
        self.objects.append(item)

    def pop(self):
        last_item = self.objects.pop()
        return last_item

    def peek(self):
        if self.is_empty():
            return None
        else:
            return self.objects[-1]

    def size(self):
        return len(self.objects)


def checking_the_balancing(data: str) -> str:
    stack = Stack()
    shablon = {
        ")": "(",
        "]": "[",
        "}": "{"
        }
    for element in data:
        if element in "([{":
            stack.push(element)
        elif element in ")]}":
            if stack.is_empty() or stack.pop() != shablon[element]:
                return print("Несбалансированно")

    if stack.is_empty():
        return print("Cбалансированно")
    else:
        return print("Несбалансированно")


input_string = input("Введите строку со скобками для проверки балансировки: ")
checking_the_balancing(input_string)