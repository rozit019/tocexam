class PDA:
    def __init__(self):
        self.start_stack = ['Z']
        self.reset()

    def reset(self):
        self.stack = self.start_stack.copy()
        self.state = 'p'

    def step(self, ch: str) -> bool:
        if ch not in '01':
            return False
        top = self.stack[-1]
        if top in '01' and ((top == '0' and ch == '1') or (top == '1' and ch == '0')):
            self.stack.pop()
        else:
            self.stack.append(ch)
        return True

    def process(self, s: str) -> bool:
        self.reset()
        for ch in s:
            if not self.step(ch):
                return False
        if len(self.stack) == 1:
            self.state = 'q'
            return True
        return False


if __name__ == '__main__':
    p = PDA()
    print("PDA for equal number of 0's and 1's:\n") 
    while True:
        s = input("Enter string (or 'exit'): ").strip()
        if s.lower() == 'exit':
            break
        res = p.process(s)
        if res:
            print(f"String ACCEPTED: '{s}'")
        else:
            print(f"String REJECTED: '{s}'")