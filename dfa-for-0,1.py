def dfa_accepts(string):
    state = 'q0'  

    for char in string:
        if state == 'q0':
            state = 'q1' if char == '0' else 'q_reject'
        elif state == 'q1':
            state = 'q2' if char == '1' else 'q_reject'
        elif state == 'q2':
            state = 'q2' if char in ['0', '1'] else 'q_reject'
        else:
            state = 'q_reject'

    return state == 'q2'


def main():
    print("Menu:\n1. Test a string\n2. Exit")

    while True:
        choice = input("Enter choice (1-2): ").strip()

        if choice == '1':
            s = input("Enter a string over {0,1}: ").strip()
            if set(s) <= {'0', '1'}:
                if dfa_accepts(s):
                    print(f"String '{s}' is ACCEPTED by the DFA.")
                else:
                    print(f"String '{s}' is REJECTED by the DFA.")
            else:
                print("Invalid input! Only '0' and '1' allowed.")
        elif choice == '2':
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Enter 1 or 2.")

if __name__ == "__main__":
    main()
