class Stack:
    def __init__(self):
        self.__stack_list = []

    def push(self, var):
        self.__stack_list.append(var)

    def pop(self):
        val = self.__stack_list[-1]
        del self.__stack_list[-1]
        return val


class AddingStack(Stack): # Inheritance
    def __init__(self):
        Stack.__init__(self) # Calling the constructor of the parent class
        self.__sum = 0

    def get_sum(self):
        return self.__sum

    def push(self, var): # Overriding the push method of the parent class
        self.__sum += var
        Stack.push(self, var)

    def pop(self):
        val = Stack.pop(self)
        self.__sum -= val
        return val


# stack_object = Stack()

# stack_object.push(3)
# stack_object.push(2)
# stack_object.push(1)

# print(stack_object.pop())
# print(stack_object.pop())
# print(stack_object.pop())




# stack_object_1 = Stack()
# stack_object_2 = Stack()

# stack_object_1.push(2)
# stack_object_2.push(stack_object_1.pop())

# print(stack_object_2.pop())




stack_object = AddingStack()

for i in range(5):
    stack_object.push(i+1)
print(stack_object.get_sum())

for i in range(5):
    print(stack_object.pop())