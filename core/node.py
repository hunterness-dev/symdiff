class Node:
    def diff(self):
        raise NotImplementedError

    def __str__(self):
        raise NotImplementedError


class Const(Node):
    def __init__(self, value):
        self.value = value

    def diff(self):
        return Const(0)

    def __str__(self):
        return str(self.value)


class Var(Node):
    def __init__(self, name="x"):
        self.name = name

    def diff(self):
        return Const(1)

    def __str__(self):
        return self.name
