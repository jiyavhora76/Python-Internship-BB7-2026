f=open("C:\\Users\\Welcome\\OneDrive\\Documents\\Python-Internship-BB7-2026\\Day10\\File IO\\my_story.txt","a")

f.write("\nDate:2026-07-22")
f.close()

f=open("C:\\Users\\Welcome\\OneDrive\\Documents\\Python-Internship-BB7-2026\\Day10\\File IO\\my_story.txt","r")

data=f.read()
print(data)