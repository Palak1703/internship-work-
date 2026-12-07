
movies = {}

# POST
def add_movie():
    movie_id = input("Enter Movie ID: ")
    name = input("Enter Movie Name: ")

    movies[movie_id] = name

    print("201 - Movie Added")


# GET
def get_movies():
    print(movies)
    print("200 - Data Retrieved")


# PUT
def update_movie():
    movie_id = input("Enter Movie ID: ")

    if movie_id in movies:
        new_name = input("Enter New Name: ")
        movies[movie_id] = new_name
        print("200 - Movie Updated")
    else:
        print("404 - Movie Not Found")


# DELETE
def delete_movie():
    movie_id = input("Enter Movie ID: ")

    if movie_id in movies:
        del movies[movie_id]
        print("200 - Movie Deleted")
    else:
        print("404 - Movie Not Found")


while True:

    print("\n1. POST - Add Movie")
    print("2. GET - View Movies")
    print("3. PUT - Update Movie")
    print("4. DELETE - Delete Movie")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_movie()
    elif choice == "2":
        get_movies()
    elif choice == "3":
        update_movie()
    elif choice == "4":
        delete_movie()
    elif choice == "5":
        break
    else:
        print("400 - Invalid Choice")


#
users = {
    "palak": "1234",
    "muskan": "5678"
}

username = input("Enter username: ")
password = input("Enter password: ")

if username in users and users[username] == password:
    print("Authentication successful!")
else:
    print("Invalid username or password")