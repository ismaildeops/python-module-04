import sys
import typing

def secure_archive(filename: str,action: str, content: str):
    print("=== Cyber Archives Security ===")
    print()
    if (action == "read"):
        print("Using 'secure_archive' to read from an inaccessible file:")
        with open(filename, "r") as file:
            print(f"(True, '{file.read()}')")
    
    elif (action == "write"):
        print("Using 'secure_archive' to write previous content to a new file:")
        with open(filename, "r") as file:
            print(f"(True, '{file.read()}')")

secure_archive("file.txt", "read", "Hello")