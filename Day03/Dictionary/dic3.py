library = {
    101: {'title': 'Python Programming', 'author': 'John Smith', 'copies': 5},
    102: {'title': 'Data Science', 'author': 'Robert Brown', 'copies': 3},
    103: {'title': 'Machine Learning', 'author': 'David Miller', 'copies': 4}
}


book_id = 101

library[book_id]["copies"] -= 1

print("Updated Library:")
print(library)