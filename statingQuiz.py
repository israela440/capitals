

amount = 3


states = open("capitalization.py")

for i in range(amount):
    with open("test"+str(i+1),"a") as f:
        f.write("Name:\nDate:\nPeriod:\n")
        f.write("                         State Capitals Quiz")

print(states)