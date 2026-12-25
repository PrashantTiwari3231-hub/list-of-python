"""List basics: creating, indexing, slicing, membership."""

tools = ["nmap", "wireshark", "burpsuite", "hashcat", "ghidra"]

print("all tools:", tools)
print("first:", tools[0])
print("last:", tools[-1])
print("slice [1:3]:", tools[1:3])
print("count:", len(tools))
print("wireshark in list:", "wireshark" in tools)

# Lists are mutable and can hold mixed types
mixed = [42, "ctf", 3.14, True]
mixed[0] = 1337
print("mixed after change:", mixed)
