import sys
import typing

if (len(sys.argv) != 2):
    print(f"Usage: {sys.argv[0]} <file>")
else:
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{sys.argv[1]}'")
    try:
        io: typing.IO = open(sys.argv[1], "r")
        print(io.read())
        print()
        print("---")
        io.close()
        print(f"File '{sys.argv[1]}' closed.")
    except OSError as Error:
        print(f"Error opening file '{sys.argv[1]}': {Error}")
io = open(sys.argv[1], "a+")
print()
print("Transform data:")
io.write("#")

file_name = input("Enter new file name (or empty): ")
if not file_name:
    print("Not saving data.")
else:
    io.write("#")
    print(io.read())