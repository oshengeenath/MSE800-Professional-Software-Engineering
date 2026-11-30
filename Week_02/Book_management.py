#Creating a dictonary inside a list
books = [
    {"title": "THE GREAT GATSBY", "author": "F. SCOTT FITZGERALD"},
    {"title": "HARRY POTTER", "author": "J.K. ROWLING"}
]

#User input
user_input = input("Enter command (ADD, REMOVE, SEARCH, EXIT): ")

#split the user input to 2 parts as 1.command 2.rest of the input
command, seperator, details = user_input.partition(" ")

#capitalize the user input
command = command.upper()
details = details.upper()

#If user input is ADD
if command == "ADD":
    #Split the details into 2 as the title and author name using the ","
    if "," in details:
        #uses the 1st comma to seperate
        title, author = details.split(",", 1)
        if title and author:
            #check Whether the user entered title is in the dictonary or not
            if any(book["title"] == title for book in books):
                print("The entered book already exisit")
            else:
                books.append({"title":title, "author":author})
        else:
            print("One input is missing please!")

    else:
        print("Invalid format use (ADD title,author)")

elif command == "REMOVE":
    #make found variable as false
    found = False
    #check Whether the user entered title is in the dictonary or not
    for book in books:
        if book["title"] == details:
            #if the title exsist in the dictonary then remove
            books.remove(book)
            print("Book removed sucessfully")
            #change found variable to false
            found = True
            break
    #if the book is not found then print it        
    if not found:
        print("Book not found")

elif command == "SEARCH":
    found = False
    for book in books:
        if book["title"] == details:
            print(f"Book found: {book['title']} by {book["author"]}")
            found = True
            break

    if not found:
        print("Book not found")

else:
    print("Invalid input try again")

