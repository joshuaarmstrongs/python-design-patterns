class Add:
    def apply(self, a, b): return a + b
class Mul:
    def apply(self, a, b): return a * b
def calc(op, a, b):
    return {"add": Add, "mul": Mul}[op]().apply(a, b)
