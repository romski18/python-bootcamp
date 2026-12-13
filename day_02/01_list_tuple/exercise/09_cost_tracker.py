def spend(expenses):
    """TODO: Add a new cost in expenses"""
    new_expenses = int(input("New expenses: "))
    expenses.append(new_expenses)

def refund(expenses):
    """TODO: Remove the last cost added (if any)"""
    remove_item = expenses.pop(-1)


def show(expenses):
    """TODO: Print the current list of expenses and total"""
    print(expenses, sum(expenses))

def main():
    running = True
    current_expenses = []

    while running:
        command = input("Command: ")
        if command == "spend":
            spend(current_expenses)
            show(current_expenses)
        elif command == "refund":
            refund(current_expenses)
            show(current_expenses)

main()
