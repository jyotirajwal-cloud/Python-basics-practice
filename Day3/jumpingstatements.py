#break condition

for i in range(1,10):
    if i==5:
        break
    print(i)

print("Exit")

for i in range(1,11):
    if i==5 or i==7 or i==9:
        continue
    print(i)

print("Done")