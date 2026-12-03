#f=open("my_story.txt","x")

#Used w for overwrite
with open("my_story.txt","w") as f:


 f.write("I want to learn python to create website")
 f.write("\nI want to learn  python to create applications")
 f.write("\nI want to learn python to do my Intership project")


f.close()