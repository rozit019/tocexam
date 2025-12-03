def dfa_accepts(string):
    state = 'q0'

    for i, char in enumerate(string, start=1):
        if state == 'q0':
            if char in ['a', 'b']:
                state = 'q1'
            else:
                state = 'q_reject'

        elif state == 'q1':
            if char == 'a':
                state = 'q2'
            else:
                state = 'q_reject'

        elif state == 'q2':
            if char in ['a', 'b']:
                state = 'q3'
            else:
                state = 'q_reject'

        elif state == 'q3':
            if char == 'b':
                state = 'q4'  
            else:
                state = 'q_reject'

        elif state == 'q4':
            if char in ['a', 'b']:
                state = 'q4'
            else:
                state = 'q_reject'

        else:
            state = 'q_reject'

    return state == 'q4' and len(string) >= 4


def main():
    print("DFA: accepts strings over {a,b} where 2nd symbol is 'a' and 4th symbol is 'b'\n")
    print("Menu:")
    print("1. Test a string")
    print("2. Exit")

    while True:
        choice = input("\nEnter your choice (1 or 2): ").strip()

        if choice == '1':
            s = input("Enter a string over {a,b}: ").strip()
            if set(s).issubset({'a', 'b'}):
                if dfa_accepts(s):
                    print(f" '{s}' is ACCEPTED by the DFA.")
                else:
                    print(f" '{s}' is REJECTED by the DFA.")
            else:
                print("⚠️ Invalid input! Only 'a' and 'b' allowed.")
        elif choice == '2':
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")


if __name__ == "__main__":
    main()
