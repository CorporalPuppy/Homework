# List of available movies
movies = ["Avatar", "The Lion King", "Titanic", "Avengers: Endgame"]
# Ticket prices
adult_price = 12.0
child_price = 8.0


def main():
    print("Available Movies:")
    for i, movie in enumerate(movies, start=1):
        print(f"{i}. {movie}")

    # User selects a movie
    choice = int(input("Enter the number of the movie you want to watch: "))
    if choice < 1 or choice > len(movies):
        print("Invalid choice. Please restart the program and try again.")
        return

    selected_movie = movies[choice - 1]
    print(f"You selected: {selected_movie}")

    # Get ticket information
    total_tickets = int(input("Enter total number of tickets: "))
    if total_tickets <= 0:
        print("Invalid number of tickets.")
        return

    num_children = int(input("Enter number of child tickets: "))
    if num_children > total_tickets:
        print("Number of child tickets cannot exceed total tickets.")
        return

    num_adults = total_tickets - num_children

    # Calculate total cost
    total_cost = (num_adults * adult_price) + (num_children * child_price)

    # Apply discount if applicable
    if total_tickets >= 5:
        discount = total_cost * 0.10
        total_cost -= discount
        print(f"You received a 10% discount: ${discount:.2f}")

    print(f"Total amount to pay: ${total_cost:.2f}")


main()