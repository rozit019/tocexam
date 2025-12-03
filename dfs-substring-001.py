def dfa_accepts(string):
    state = 'q0'

    for char in string:
        if state == 'q0':
            state = 'q1' if char == '0' else 'q0'
        elif state == 'q1':
            state = 'q2' if char == '0' else 'q0'
        elif state == 'q2':
            state = 'q2' if char == '0' else ('q3' if char == '1' else 'q0')
        elif state == 'q3':
            state = 'q3'  

    return state == 'q3'


def main():
    print("Menu:\n1. Test a string\n2. Exit")

    while True:
        choice = input("Enter your choice (1-2): ").strip()
        if choice == '1':
            s = input("Enter a string over {0,1}: ").strip()
            if set(s) <= {'0', '1'}:
                if dfa_accepts(s):
                    print(f"String '{s}' is ACCEPTED (contains '001').")
                else:
                    print(f"String '{s}' is REJECTED (does not contain '001').")
            else:
                print("Invalid input! String must only contain '0' and '1'.")
        elif choice == '2':
            print("Exiting program.")
            break
        else:
            print("Invalid choice! Please enter 1 or 2.")

if __name__ == "__main__":
    main()
