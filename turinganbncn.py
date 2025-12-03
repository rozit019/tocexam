class TuringMachine:
    def __init__(self):
        self.tape = ["_"] * 200
        self.head = 100
      

    def reset(self, s):
        self.tape = ["_"] * 200
        self.head = 100
       
        for i, ch in enumerate(s):
            self.tape[self.head + i] = ch

    def move(self, d):
        self.head += 1 if d == "R" else -1

    def process(self, s):
        self.reset(s)
        if not s: return False

        while True:
            self.head = 100 
        
            while True:
                sym = self.tape[self.head]
                if sym == 'a': break
                if sym == 'X': self.move('R'); continue
                if sym in ['Y', 'Z', '_']:
                    
                    i = self.head
                    while self.tape[i] in ['Y', 'Z']:
                        i += 1
                    if self.tape[i] == '_':
                        return True
                    return False
                return False
            
            self.tape[self.head] = 'X'
            self.move('R')
            
          
            while True:
                sym = self.tape[self.head]
                if sym == 'b': self.tape[self.head] = 'Y'; break
                if sym in ['a', 'X', 'Y', 'Z']: self.move('R'); continue
                return False
            
            self.move('R')
            
            
            while True:
                sym = self.tape[self.head]
                if sym == 'c': self.tape[self.head] = 'Z'; break
                if sym in ['b', 'Y', 'Z']: self.move('R'); continue
                return False
            
        
            self.move('L')
            while self.tape[self.head] not in ['X', 'a', '_']:
                self.move('L')

if __name__ == '__main__':   
    print("Turing Machine for aⁿbⁿcⁿ")
    while True:
        s = input("\nString (or 'exit'): ").strip()
        if s.lower() == "exit": break
        tm = TuringMachine()
        print(f"{'✓ ACCEPTED' if tm.process(s) else '✗ REJECTED'}: '{s}'")
