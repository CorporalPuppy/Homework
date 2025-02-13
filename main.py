# List of available movies
movies = ["Avatar", "The Lion King", "Titanic", "Avengers: Endgame"]
# Ticket prices
adult_price = 12.0
child_price = 8.0

def get_valid_input(message, max_int):
    while True:
        try:
            value = int(input(f" {message}"))
            if value > 0 and value <= max_int:
                print(f"You have chosen {value}")
                return value
            else:
                print(f"Please enter a number less than or equal to {max_int}")
        except ValueError:
            print("Please enter a number and not a character e.g. 1,2,3,....")

def main():
    print("Available Movies:")
    for i, movie in enumerate(movies, start=1):
        print(f"{i}. {movie}")

    choice = get_valid_input("Enter the number of the movie you want to watch: ", 4)
    selected_movie = movies[choice - 1]
    print(f"You selected: {selected_movie}")

    total_tickets = get_valid_input("Enter total number of tickets: ", 99)

    num_children = get_valid_input("Enter number of child tickets: ", total_tickets)
    num_adults = total_tickets - num_children

    total_cost = (num_adults * adult_price) + (num_children * child_price)

    if total_tickets >= 5:
        discount = total_cost * 0.10
        total_cost -= discount
        print(f"You received a 10% discount: ${discount}")

    print(f"Total amount to pay: ${total_cost}")


main()