def nfa_accepts(string):
    current_states = {'q0'} 

    for symbol in string:
        next_states = set()
        for state in current_states:
            if state == 'q0':
                if symbol == '0':
                    next_states.add('q1')
                else:
                    next_states.add('q0') 
            elif state == 'q1':
                if symbol == '0':
                    next_states.add('q1')  
                elif symbol == '1':
                    next_states.add('q2')  
            elif state == 'q2':
            
                if symbol == '0':
                    next_states.add('q1')
                else:
                    next_states.add('q0')
        current_states = next_states


    return 'q2' in current_states

def main():
    print("NFA to accept strings ending with '01' over {0,1}\n")
    print("Menu:")
    print("1. Test a string")
    print("2. Exit")

    while True:
        choice = input("\nEnter your choice (1 or 2): ").strip()

        if choice == '1':
            s = input("Enter a string over {0,1}: ").strip()
            if set(s).issubset({'0', '1'}):
                if nfa_accepts(s):
                    print(f" '{s}' is ACCEPTED by the NFA.")
                else:
                    print(f" '{s}' is REJECTED by the NFA.")
            else:
                print("⚠️ Invalid input! Only '0' and '1' allowed.")
        elif choice == '2':
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    main()
