a = str(input("Enter a word: "))
l = []
for i in range(len(a)):
    l.append(a[i])
print(l)

for i in range(len(l)):
    for j in range(i+1, len(l)+1):
        for x in range(i, j):
            print(l[x], end="")
        print()
