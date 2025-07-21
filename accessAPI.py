import requests

def get_summary(book, chapter):
    base_url = 'https://openscriptureapi.org/api/scriptures/v1/lds/en/volume/bookofmormon/'
    # Create a URL string that will access the API for the given book and chapter
    url = f"{base_url}{book.lower()}/{chapter}"
    # Use the requests.get() method to access the API and return the JSON data
    response = requests.get(url)
    data = response.json()
    # Extract the summary from the JSON data and return it
    return data['chapter']['summary']


def run_summary_tool():
    # Print a welcome message as shown in the example
    print("Welcome to the Book of Mormon Summary Tool!")
    
    # Use a while loop to allow the user to input a book and chapter
    while True:
        # Ask the user for the book and chapter they would like to view a summary of
        book = input("Enter the book name: ")
        chapter = input("Enter the chapter number: ")
        
        try:
            # Use the get_summary() function to retrieve the summary and print it
            summary = get_summary(book, chapter)
            print(f"\nSummary: {summary}\n")
        except KeyError:
            # If the book or chapter is invalid, catch the KeyError and print an error message
            print("Error: Invalid book or chapter. Please try again.\n")
        
        # Ask the user if they would like to view another summary
        continue_choice = input("Would you like to view another summary? (y/n): ")
        if continue_choice.lower() != 'y':
            # If the user does not want to view another summary, print thank you message
            print("Thank you for using Book of Mormon Summary Tool!")
            break


if __name__ == "__main__":
    run_summary_tool()