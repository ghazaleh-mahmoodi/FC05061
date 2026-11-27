def head():
    print("     ^      ")
    print(r"    /|\     ")
    print(r"   //|\\    ")
    print(r"  ///|\\\   ")

def body():
    print(" +*******+  ")
    print(" +*******+  ")
    head()
    print(" +*******+  	")
    print(" +*******+  ")

def line():
    print(" +-------+  ")

# first option
# head()
# line()
# body()
# line()
# body()
# line()
# head()

# Second Option : use for loop
head()

for i in range(2):
    line()
    body()

line()
head()