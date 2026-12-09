         

def update_today_prices():
    """Asks the user for new prices and overwrites the text file with today's rates."""
    print("\n--- ENTER TODAY'S MARKET RATES ---")
    print("Type 'done' as the product name when you are finished entering items.")
    
    # Using 'w' mode completely overwrites yesterday's rates with fresh daily data
    with open("market_rates.txt", "w") as file:
        while True:
            product = input("\nEnter product name: ").strip().capitalize()
            
            # Check if the user wants to stop entering items
            if product.lower() == 'done':
                break
                
            if not product:
                print("Product name cannot be empty. Please try again.")
                continue
            
            # Using try-except to catch invalid input if the user types letters for the price
            try:
                price = float(input(f"Enter today's price for {product} (Rs.): "))
                if price < 0:
                    print("Price cannot be negative. Please enter a valid rate.")
                    continue
                
                # Format the data as 'Product:Price' and write a new line to the text file
                file.write(f"{product}:{price}\n")
                print(f"✓ Saved: {product} = Rs. {price}")
                
            except ValueError:
                print("❌ Invalid input! Please enter numbers only for the price.")

    print("\nDaily prices updated successfully!")


def view_market_rates():
    """Reads the text file line by line and displays today's price board."""
    print("\n=========================================")
    print("       TODAY'S OFFICIAL MARKET BOARD     ")
    print("=========================================")
    
    # Check if the file exists before attempting to open it to prevent a crash
    if not os.path.exists("market_rates.txt"):
        print("No market rates have been recorded today yet.")
        print("Please choose Option 1 from the menu to set the rates first.")
        print("=========================================")
        return

    # Open the file in read mode ('r')
    with open("market_rates.txt", "r") as file:
        print(f"{'Product Name':<25}{'Today\'s Price':<15}")
        print("-" * 40)
        
        # Sequential loop to read the text file line by line
        for line in file:
            # 1. Use .strip() to remove the hidden newline character (\n)
            cleaned_line = line.strip()
            
            # 2. Use .split(':') to break the string into a product name and a price
            data = cleaned_line.split(":")
            
            product_name = data[0]
            price_value = data[1]
            
            # 3. Print the columns formatted neatly using string alignment
            print(f"{product_name:<25}Rs. {price_value:<15}")
            
    print("=========================================")


def main():
    """The master control menu loop that links everything together."""
    while True:
        print("\n=== DAILY MARKET PRICE UPDATER ===")
        print("1. Set Today's Fresh Market Rates (Manager)")
        print("2. View Current Market Board (Viewer)")
        print("3. Exit Program")
        
        choice = input("\nSelect an option (1-3): ").strip()
        
        if choice == '1':
            update_today_prices()
        elif choice == '2':
            view_market_rates()
        elif choice == '3':
            print("\nExiting program. Have a wonderful day!")
            break
        else:
            print("Invalid selection! Please type 1, 2, or 3.")


if __name__ == "__main__":
    