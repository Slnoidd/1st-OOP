class MyClass:
	# List Manipulation in Python
    #append, insert, extend, pop, sort, reverse, clear, remove, copy, count, index, slice,  and more


    # Example of using list methods in Python
    # Initialize an empty list
    my_list = []
    def x():
        my_list = []
        print(my_list)
        print('      ')
    # Append elements to the list
    my_list.append(1)
    my_list.append(2)
    my_list.append(3)

    # Insert an element at a specific position
    my_list.insert(1, 4)  # Insert 4 at index 1

    # Extend the list with another iterable
    my_list.extend([5, 6, 7])  # Add multiple elements

    # Pop an element from the list (removes and returns the last element)
    popped_element = my_list.pop()  # Removes and returns the last element

    # Sort the list in ascending order
    my_list.sort()  # Sorts the list in place

    # Reverse the order of the list
    my_list.reverse()  # Reverses the list in place

    # Clear all elements from the list
    my_list.clear()  # Removes all elements from the list

    # Remove a specific element from the list
    #my_list.remove()  # Removes the first occurrence of 3

    # Copy the list to another list
    my_list_copy = my_list.copy()  # Creates a shallow copy of the list

    # Count occurrences of an element in the list
    count_of_2 = my_list.count(2)  # Counts how many times 2 appears in the list

    my_list = [1, 2, 3, 4, 5]
    # Find the index of an element in the list
    index_of_4 = my_list.index(4)  # Returns the index of the first occurrence of 4
    print(index_of_4)
    
    pass

data = [ 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 ]

#data2 = data.copy()
#data.extend(data2)
#data2.clear()
#print(f' jumlah = {len(data2)}')


