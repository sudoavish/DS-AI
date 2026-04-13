file = open('test.txt','r')

### Reading a file

'''
for line in file:
    print(line)
'''
# print(file.read()) # reads the whole file
# print(file.read(10)) # reads first 10 characters
# print(file.readline(2)) # same as above read(x) 
# print(file.readline()) # reads the first line
# file.close() # always close the file after use

### Writing to a file

# file = open('test.txt','w') # opening the file in write mode will erase the existing content of the file
# file.write("This is a write operation\n")
# file.write("Meow Meow")
# file.close()

# file = open('test.txt', 'r')
# print(file.read()) # This will print "This is a write operation"
# file.close()

### Appending to a file

# file = open('test.txt', 'a') # opening the file in append mode will not erase the existing content of the file
# file.write("\nThis is an append operation")
# file.close()

# file = open('test.txt', 'r')
# print(file.read()) # This will print "This is a write operation\nThis is an append operation"


### Reading csv files

# import pandas as pd
# df = pd.read_csv('Churn_Modelling.csv')
# print(df.head(5))