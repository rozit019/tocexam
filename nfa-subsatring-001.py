def nfa_accepts(s):
    state = 'q0'  

    for ch in s:
        if state == 'q0':
            state = 'q1' if ch == '0' else 'q0'
        elif state == 'q1':
            state = 'q2' if ch == '0' else 'q0'
        elif state == 'q2':
            state = 'q3' if ch == '1' else 'q2'
        elif state == "q3":
  
            state = 'q3'

    return state == 'q3'

def main():
    print("Check if string contains substring '001' over {0,1}")
    print("Menu:\n1. Test string\n2. Exit")

    while True:
        choice = input("\nEnter choice (1 or 2): ").strip()
        if choice == '1':
            s = input("Enter string: ").strip()
            if set(s) <= {'0', '1'}:
                if nfa_accepts(s):
                    print(f" '{s}' is accepted '")
                else:
                    print(f" '{s}' is not accepted")
            else:
                print("Only '0' and '1' allowed!")
        elif choice == '2':
            break
        else:
            print("Invalid choice. Enter 1 or 2.")

if __name__ == "__main__":
    main()
