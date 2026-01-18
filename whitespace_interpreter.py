class WhitespaceInterpreter:
    def __init__(self, raw_program):
        self.program = self.translate(raw_program)
        self.ip = 0
        self.stack = []

    # Convert \s \t \n into real whitespace
    def translate(self, raw):
        out = []
        i = 0
        while i < len(raw):
            if raw[i] == "#":
                while i < len(raw) and raw[i] != "\n":
                    i += 1
            elif raw[i] == "\\" and i + 1 < len(raw):
                if raw[i + 1] == "s":
                    out.append(" ")
                elif raw[i + 1] == "t":
                    out.append("\t")
                elif raw[i + 1] == "n":
                    out.append("\n")
                i += 2
            else:
                i += 1
        return out

    def read(self):
        if self.ip >= len(self.program):
            raise RuntimeError("Unexpected end of program")
        c = self.program[self.ip]
        self.ip += 1
        return c

    def read_number(self):
        sign = 1
        if self.read() == "\t":
            sign = -1

        bits = ""
        while True:
            c = self.read()
            if c == "\n":
                break
            bits += "0" if c == " " else "1"

        return sign * int(bits or "0", 2)

    def run(self):
        while self.ip < len(self.program):
            c = self.read()

            # PUSH
            if c == " ":
                if self.read() == " ":
                    self.stack.append(self.read_number())

            # ARITHMETIC (SUBTRACT)
            elif c == "\t":
                if self.read() == " ":
                    if len(self.stack) < 2:
                        raise RuntimeError("Stack underflow on subtract")
                    b = self.stack.pop()
                    a = self.stack.pop()
                    self.stack.append(a - b)

            # I/O & END
            elif c == "\n":
                c2 = self.read()

                # PRINT NUMBER
                if c2 == "\t":
                    self.read()
                    print(self.stack.pop(), end="")

                # END PROGRAM
                elif c2 == "\n":
                    break

