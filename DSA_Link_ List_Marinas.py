# The Node class is the basic building block of our linked list.
# Each node holds data and a pointer to the next node.
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None



class LinkedList:


    def __init__(self):
        self.head = None
        self.tail = None



    def print_list(self):

        current_node = self.head
        elements = []
        while current_node:
            elements.append(str(current_node.data))
            current_node = current_node.next
        print("List: " + " -> ".join(elements) + " -> None")

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

   #Assignment
    # a. remove_beginning(self)
    def remove_beginning(self):
        """
        Removes the first node and returns its data.
        Returns None if the list is empty.
        """
        # 1. Check if the list is empty.
        if self.head is None:
            print("Cannot remove: List is empty.")
            return None

        # 2. Store the data and the old head node so we can return the data.
        removed_data = self.head.data
        old_head = self.head

        # 3. Move the head pointer to the next node in the sequence.
        self.head = old_head.next

        # 4. If the old head was the only node (making the list empty now),
        # we must also update the tail.
        if self.head is None:
            self.tail = None

        # 5. Return the data from the removed node.
        # We don't need to explicitly delete old_head, Python's garbage collector handles it.
        return removed_data

    # b. remove_at_end(self)
    def remove_at_end(self):
        """
        Removes the last node (tail) and returns its data.
        Returns None if the list is empty.
        """
        # 1. Check for an empty list.
        if self.head is None:
            print("Cannot remove: List is empty.")
            return None

        # 2. Handle the special case: only one node in the list.
        if self.head == self.tail:
            removed_data = self.head.data
            self.head = None
            self.tail = None
            return removed_data

        # 3. If there are multiple nodes, we need to find the node *before* the tail.
        current = self.head
        previous = None

        while current.next is not None:
            previous = current  # Keep track of the node we just passed
            current = current.next  # Move to the next node

        # When the loop ends, 'current' is the tail, and 'previous' is the
        # second-to-last node.

        # 4. Store the data of the tail to return it later.
        removed_data = current.data

        # 5. Break the link: set the new tail's 'next' pointer to None.
        previous.next = None

        # 6. Update the list's 'tail' reference to the 'previous' node.
        self.tail = previous

        # 7. Return the data.
        return removed_data

    # c. remove_at(self, data)
    def remove_at(self, data):
        """
        Searches for the first occurrence of 'data', removes the node, and
        returns the data. Returns None if the data is not found.
        """
        current = self.head
        previous = None

        # 1. Loop through the list to find the node with the matching data.
        while current is not None:
            if current.data == data:
                # MATCH FOUND! Time to remove it.

                # 2. Special Case: If the head is the node to remove (previous is None)
                if previous is None:
                    # We can just use our existing remove_beginning method!
                    return self.remove_beginning()

                # 3. General Case: The node is somewhere in the middle (or the end).
                # Link the previous node to the one *after* the current node.
                previous.next = current.next

                # 4. If we removed the tail, update the tail reference.
                if current == self.tail:
                    self.tail = previous

                # 5. Return the data of the removed node.
                return current.data

            # If no match, move both pointers forward.
            previous = current
            current = current.next

        # 6. If the loop finishes without finding the data.
        print(f"Data '{data}' not found in the list.")
        return None


# --- Testing the code with examples ---

print("--- Testing My Linked List ---")
my_list = LinkedList()
print("1. Initial List:")
my_list.print_list()

# Add some initial elements
my_list.insert_at_end("A")
my_list.insert_at_end("B")
my_list.insert_at_end("C")
my_list.insert_at_end("D")
print("\n2. List after adding A, B, C, D:")
my_list.print_list()

# Testing a. remove_beginning()
print("\n3. Testing remove_beginning:")
removed_b = my_list.remove_beginning()
print(f"Removed data from beginning: {removed_b}")
my_list.print_list()  # Should be B -> C -> D -> None

# Testing b. remove_at_end()
print("\n4. Testing remove_at_end:")
removed_e = my_list.remove_at_end()
print(f"Removed data from end: {removed_e}")
my_list.print_list()  # Should be B -> C -> None

# Testing c. remove_at(data)
print("\n5. Testing remove_at ('B'):")
removed_at_B = my_list.remove_at("B")
print(f"Removed data from list: {removed_at_B}")
my_list.print_list()  # Should be C -> None

# Testing removing the last remaining element (remove_at using remove_beginning)
print("\n6. Testing remove_at ('C') - Last element:")
removed_at_C = my_list.remove_at("C")
print(f"Removed data from list: {removed_at_C}")
my_list.print_list()  # Should be empty

# Testing removals on an empty list
print("\n7. Testing removal on empty list:")
removed_empty = my_list.remove_beginning()
print(f"Removed data: {removed_empty}")  # Should print None
my_list.remove_at("Z")  # Should print data not found
