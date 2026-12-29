l1 = [15,18,14,20,17,25,19]

for i in range(1, len(l1)):
    if l1[i] > l1[i - 1]:
        print(l1[i])