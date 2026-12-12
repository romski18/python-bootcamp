total = 0
running = True
while running:
    command = input("Provide command: ")
    if command == "add":
        total += int(input("input_number: "))
        print(total)

        # TODO: Ask for number
        # TODO: Add that number to the total
        # TODO: Print the current total
        pass
    if command == "sub":
        total -= int(input("input_number: "))
        print(total)

        # TODO: Ask for number
        # TODO: Add that number to the total
        # TODO: Print the current total
        pass
    elif command == "exit":
        running = False
