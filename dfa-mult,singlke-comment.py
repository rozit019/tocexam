def is_c_comment(s):
    if s.strip().startswith("//"):
        return "Single-line comment"
    elif s.strip().startswith("/*") and s.strip().endswith("*/"):
        return "Multi-line comment"
    else:
        return "Not a valid C comment"

print("\n1. Check C comment\n2. Exit")
while True:
    choice = input("Enter choice: ")

    if choice == '1':
        text = input("Enter string to check: ")
        print(is_c_comment(text))
    elif choice == '2':
        print("Exiting....")
        break
    else:
        print("Invalid choice.")
