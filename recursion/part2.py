def print_1_to_n(i, n):
    if i > n:
        return
    print(i, end=" ")            # print before recursion call
    print_1_to_n(i + 1, n)       # recursive call after printing

if __name__ == "__main__":
    n = 5
    # Printing 1 to N
    print_1_to_n(1, n)