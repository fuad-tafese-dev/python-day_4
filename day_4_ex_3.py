import random
"""
row1 = ["⬜", "⬜", "⬜"]
row2 = ["⬜", "⬜", "⬜"]
row3 = ["⬜", "⬜", "⬜"]
mmap = [row1, row2, row3]
print(f" {row1}\n {row2}\n {row3}")
print("Where do you want to put the treasure? Navigate by Specifying the column, & row\nlike (column2,row3) would be entered as 23 ")
position = input("Where do you want to put the treasure? \n")
"""
"""
column = int(position[0]) - 1
row = int(position[1]) - 1
mmap[row][column] = " X"

print(f"{row1}\n{row2}\n{row3}")

print("      1       2       3")
print(f"1 {row1}\n2 {row2}\n3 {row3}")
print("Where do you want to put the treasure? Navigate by Specifying the column,& row\nlike (column2,row3) would be entered as 23 ")
#print(map)
position = input("Where do you want to put the treasure? \n")
#print(len(mmap))
if position == "11":
    row1[0] = "  X "
    print("      1       2       3")
    print(f"1 {row1}\n2 {row2}\n3 {row3}")
elif position == "12":
    row1[1] = "  X  "
    print("      1       2       3")
    print(f"1 {row1}\n2 {row2}\n3 {row3}")
elif position == "13":
    row1[2] = "  X "
    print("      1       2       3")
    print(f"1 {row1}\n2 {row2}\n3 {row3}")
elif position == "21":
    row2[0] = "  X "
    print("      1       2       3")
    print(f"1 {row1}\n2 {row2}\n3 {row3}")
elif position == "22":
    row2[1] = "  X  "
    print("      1       2       3")
    print(f"1 {row1}\n2 {row2}\n3 {row3}")
elif position == "23":
    row2[2] = "  X "
    print("      1       2       3")
    print(f"1 {row1}\n2 {row2}\n3 {row3}")
elif position == "31":
    row3[0] = "  X "
    print("      1       2       3")
    print(f"1 {row1}\n2 {row2}\n3 {row3}")
elif position == "32":
    row3[1] = "  X  "
    print("      1       2       3")
    print(f"1 {row1}\n2 {row2}\n3 {row3}")
elif position == "33":
    row3[2] = "  X "
    print("      1       2       3")
    print(f"1 {row1}\n2 {row2}\n3 {row3}")
else:
    print("You entered a wrong no")
    """




