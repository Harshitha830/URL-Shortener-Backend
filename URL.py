import random
import string

# dictionary to store short -> long url
url_database = {}

# dictionary to store click analytics
click_count = {}


# function to generate random short code
def generate_code(length=6):
    characters = string.ascii_letters + string.digits
    short_code = ''.join(random.choice(characters) for i in range(length))
    return short_code


# function to shorten URL
def shorten_url(long_url):

    code = generate_code()

    # store mapping
    url_database[code] = long_url
    click_count[code] = 0

    short_url = "short.ly/" + code
    return short_url


# function to open short url
def open_url(code):

    if code in url_database:

        # increase click count
        click_count[code] += 1

        return url_database[code]

    else:
        return "URL not found"


# function to show analytics
def show_analysis():

    print("\nURL ANALYTICS")
    for code in url_database:
        print("Short URL:", "short.ly/" + code)
        print("Original URL:", url_database[code])
        print("Clicks:", click_count[code])
        print("---------------------")


# menu system
while True:

    print("\n1. Shorten URL")
    print("2. Open Short URL")
    print("3. Show Analytics")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        long_url = input("Enter long URL: ")
        short_url = shorten_url(long_url)

        print("Short URL created:", short_url)

    elif choice == "2":

        code = input("Enter short code: ")
        original = open_url(code)

        print("Redirecting to:", original)

    elif choice == "3":

        show_analysis()

    elif choice == "4":

        break

    else:
        print("Invalid choice")