with open("C:\\Users\\Welcome\\OneDrive\\Documents\\Python-Internship-BB7-2026\\Day10\\File IO\\input.txt","r") as f:
    data=f.read()
    print(data)
    
with open("C:\\Users\\Welcome\\OneDrive\\Documents\\Python-Internship-BB7-2026\\Day10\\File IO\\copy.txt","w") as f:
    f.write(data)
    
print("Program copied succesfully")        
    