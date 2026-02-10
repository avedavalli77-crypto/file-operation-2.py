# create a new file
new_file = open('Deeksha', 'x')
new_file.close()

# check if a file exists
import os
print("Check if my file exists.....")
if os.path.exists("shara.txt"):
    os.remove("shara.txt")
else:
    print("File does not exists")

# create a new file if does not exists
new_file = open('shara', 'w')    
file.write("Hi I'm Penguin I'm 1 years old")
my_file.close()

# delete file named coding
os.remove('Codingal.txt')

# delete the folder
os.rmdir('Folder')