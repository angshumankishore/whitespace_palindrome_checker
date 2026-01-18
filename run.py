from whitespace_interpreter import WhitespaceInterpreter

with open("program.ws", "r") as f:
    program = f.read()

interpreter = WhitespaceInterpreter(program)
interpreter.run()

