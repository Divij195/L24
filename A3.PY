x = frozenset([10,20,30])
y = frozenset([20,30,40])

print(x.isdisjoint(y))
print(x.difference(y))
print(x | y)