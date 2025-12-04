

#name function
def bubble_sort(seq):
    # one iteration per each element - Go through the list once per element
    # i represents the number of elements that are already sorted
    #(correct position).
    for i in range(len(seq)):
    # compare the pairs of elements that are not sorted yet - not necessarily in their final position yet
    # -  and swap if necessary
        for j in range(len(seq)-i -1):
            if seq [j] > seq[j+1]:   #if element to left is greater than element to the right swap them with tuple assignment
            #If the elements are not in order swap them
                seq[j], seq[j+1] = seq[j+1], seq[j]

my_list = [1, 8, 5, 2, 0]

print(my_list)
bubble_sort(my_list)
print(my_list)