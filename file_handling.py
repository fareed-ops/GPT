

readable_file = open("demo.txt","r")
file = readable_file.read()
print(file)
readable_file.close()

appendable_file = open("demo.txt","a")
appendable_file.write("this is from the appendable file")
appendable_file.close()

print(file)