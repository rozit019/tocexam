class PDA:
    def __init__(self):
        self.start_stack = ['Z']
        self.reset()

    def reset(self):
        self.stack = self.start_stack.copy()
        self.state = 'p'

    def process(self, s):
        self.reset()
        self.seen_one = False
        for ch in s:
            if ch not in '01':
                return False
            if ch == '0':
                if self.seen_one:
                    return False
                self.stack.append('0')
            else:
                self.seen_one = True  
                if self.stack[-1] == '0':
                    self.stack.pop()
                else:
                    return False
        if len(self.stack) == 1:
            self.state = 'q'
            return True
        return False

if __name__ == '__main__':
    print("PDA for 0ⁿ1ⁿ")
    while True:
        s = input("String (or 'exit'): ").strip()
        if s == 'exit': break
        if not all(c in '01' for c in s): print("Only 0/1!"); continue
        pda = PDA()
        print(f"{'String ACCEPTED' if pda.process(s) else 'String REJECTED'} '{s}'")
