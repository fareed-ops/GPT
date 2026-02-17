notes = input("Enter your notes: ")

file =  open("notes.txt","a")

file.write(notes)
file.close()