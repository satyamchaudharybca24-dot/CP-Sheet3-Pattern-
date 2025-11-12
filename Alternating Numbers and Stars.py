for i in range(1, 6):
    row = ""
    for j in range(1, i + 1):
        if j % 2 == 0:
            row += "* "
        else:
            row += str(j) + " "
    print(row.strip())
