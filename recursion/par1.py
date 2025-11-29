# Recursive function to print numbers from 1 to N
def print_1_to_n(i, n):
    if i > n:
        return
    print_1_to_n(i + 1, n)  # recursive call before printing
    print(i, end=" ")        # print after recursion call

if __name__ == "__main__":
    n = 5
    # Printing 1 to N
    print_1_to_n(1, n)
