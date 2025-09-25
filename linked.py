# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# LinkedList class
class LinkedList:
    def __init__(self):
        self.head = None
    def insert_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    def insert_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node
    def delete_first(self):
        if not self.head:
            print("List is empty!")
            return None
        popped_data = self.head.data
        self.head = self.head.next
        return popped_data
    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

# Now you can create stack/queue
if __name__ == "__main__":
    stack = LinkedList()  #LinkedList is defined
    queue = LinkedList()

    while True:
        print("\n--- Choose Data Structure ---")
        print("1. Stack")
        print("2. Queue")
        print("3. Exit")
        choice = input("Enter your choice (1-3): ")

        if choice == "1":  # Stack menu
            while True:
                print("\n--- Stack Menu ---")
                print("1. Push")
                print("2. Pop")
                print("3. Display")
                print("4. Back")
                sc = input("Enter your choice (1-4): ")

                if sc == "1":
                    val = input("Enter value to push: ")
                    stack.insert_beginning(val)  # push
                elif sc == "2":
                    popped = stack.delete_first()  # pop
                    if popped is not None:
                        print(f"Popped: {popped}")
                elif sc == "3":
                    print("Stack (top -> bottom):")
                    stack.display()
                elif sc == "4":
                    break
                else:
                    print("Invalid choice!")

        elif choice == "2":  # Queue menu
            while True:
                print("\n--- Queue Menu ---")
                print("1. Enqueue (insert_end)")
                print("2. Dequeue (delete_first)")
                print("3. Insert at beginning")
                print("4. Insert at end")
                print("5. Display")
                print("6. Back")
                qc = input("Enter your choice (1-6): ")

                if qc == "1":
                    val = input("Enter value to enqueue: ")
                    queue.insert_end(val)  # enqueue
                elif qc == "2":
                    dequeued = queue.delete_first()  # dequeue
                    if dequeued is not None:
                        print(f"Dequeued: {dequeued}")
                elif qc == "3":
                    val = input("Enter value to insert at beginning: ")
                    queue.insert_beginning(val)
                elif qc == "4":
                    val = input("Enter value to insert at end: ")
                    queue.insert_end(val)
                elif qc == "5":
                    print("Queue:")
                    queue.display()
                elif qc == "6":
                    break
                else:
                    print("Invalid choice!")

        elif choice == "3":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice!")
