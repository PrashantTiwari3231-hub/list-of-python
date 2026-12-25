"""Common list methods: append, extend, insert, pop, sort, reverse."""

ports = [80, 443, 22]
ports.append(8080)
print("after append:", ports)

ports.extend([53, 3306])
print("after extend:", ports)

ports.insert(0, 21)
print("after insert at 0:", ports)

removed = ports.pop()
print("popped:", removed, "| remaining:", ports)

ports.sort()
print("sorted:", ports)

ports.reverse()
print("reversed:", ports)
