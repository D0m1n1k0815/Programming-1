while True:
    cmd = input("Command (add / show / quit): ")

    if cmd == "quit":
        print("Goodbye!")
        break
    elif cmd == "add":
        item_name = input("Enter name: ")
        print("Added:", item_name)
    elif cmd == "show":
        print("Showing all items...")
    else:
        print("Unknown command!")