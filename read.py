# open('example.txt', 'r')  # Correct usage
# open a file in read mode
open('example.txt', 'r')

# Example of reading a file
with open('example.txt', 'r') as file: data = file.read() 
print(data) 

#Example of writing a file
with open('example.txt', 'w') as file: file.write('Hello, World! I am Amanatullahi Ibrahim. Known as amana for shorts.')
print(file)

# example of appending to a file
with open('example.txt', 'a') as file: file.write(' I am a software developer.')
print(file)

#handling exceptions

try:
    with open('output.txt', "r") as file: data = file.read()

except FileNotFoundError:
    print("File not found. Please check the file path.")

finally:
    file.close()

# Lets practice some task
#write to input.text
with open('input.txt', 'w') as file: data = file.write('I was a student of computer science in the year 2020/2021. I am currently a student of computer science in the year 2023/2024.')

#read from input.txt
with open('input.txt', 'r') as file: data = file.read()

# split the data into words 
data = data.split()

# Count the number of words in the file
data = len(data)
print(f'The number of words in the file is: {data}')

#covert the content of input.txt to uppercase
with open('input.txt', 'r') as file: data = file.read().upper()
print(data)

#Add the processed text and the word count to example.txt
with open('example.txt', 'a') as file: 
    file.write(f'The number of words in the file is: {data}\n')
    file.write(data)


