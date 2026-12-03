with open("C:\\Users\\Welcome\\OneDrive\\Documents\\Python-Internship-BB7-2026\\Day10\\File IO\\my_story.txt","r") as f:
    for line in f:
        
     print(line.strip())
     print("Length of line:",len(line.strip()))
     print()
     
     