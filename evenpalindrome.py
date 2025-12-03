class TuringMachine:
    def __init__(self):
        self.tape = ['_'] * 50
        self.head = 25
    
    def move(self, d):
        self.head += 1 if d == 'R' else -1
    
    def reset(self, s):
        self.tape = ['_'] * 50
        self.head = 25
        for i, ch in enumerate(s):
            self.tape[self.head + i] = ch

    def process(self, s):
        self.reset(s)

        state = 'p'
        expected = None

        while True:
            sym = self.tape[self.head]

            if state == 'p':
                if sym in ('a', 'b'):
                    self.move('R')
                elif sym == '_':
                   
                    self.move('L')
                    state = 'q'

            elif state == 'q':
                if sym in ('X', 'Y'):
                    self.move('R')
                    state = 's'
                elif sym in ('a', 'b'):
                    expected = sym
                    self.tape[self.head] = 'X' if sym == 'a' else 'Y'
                    self.move('L')
                    state = 'r'
                else:
                    return False

            elif state == 'r':
               
                if self.tape[self.head] != '_':
                    self.move('L')
                    continue
               
                self.move('R')
                sym2 = self.tape[self.head]
                if sym2 == expected:
                  
                    self.tape[self.head] = 'X' if sym2 == 'a' else 'Y'
                    
                    while self.tape[self.head] != '_':
                        self.move('R')
                    
                    self.move('L')
                    state = 'q'
                else:
                    return False
            elif state == 's':
                return True

if __name__ == '__main__':   
    print("Turing Machine for Even-Length Palindromes")
    while True:
        s = input("\nString (or 'exit'): ").strip()
        if s.lower() == 'exit': break
        if len(s) % 2 != 0:
            print("Error: Length must be even!")
            continue
        tm = TuringMachine()
        print(f"{'✓ ACCEPTED' if tm.process(s) else '✗ REJECTED'}: '{s}'")

