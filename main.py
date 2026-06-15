from read import load_products
from operations import process_sale, process_restock

# ========== MAIN PROGRAM ==========

def display_welcome():
    """Show welcome message."""
    # Displays the store name and welcome header
    print("\n")
    print("\t\t\t\t\t Ashlesha's WeCare Skincare Store")
    print("\t\t\t\tLokanthali, Bhaktapur, Nepal | Phone: 9848801802")
    print("\n")
    print("-" * 100)
    print("\t\t\t\t\t   Welcome!")
    print("-" * 100)

def main():
    """Main program loop."""
    # Show welcome message first
    display_welcome()
    
    # Load existing products from file
    products = load_products()
    
    while True:
        # Show menu options to user
        print("\n=== MAIN MENU ===")
        print("1. Make a Sale")
        print("2. Restock Inventory")
        print("3. Exit")
        
        try:
            choice = int(input("Enter Choice: "))
            
            if choice == 1:
                # Start sales process
                process_sale(products)
            elif choice == 2:
                # Start restocking process
                process_restock(products)
            elif choice == 3:
                # Exit the program
                print("\nThank you for using Ashlesha's WeCare Skincare Store!")
                break
            else:
                print("Error: Invalid choice!")
                
        except ValueError:
            # Handle invalid (non-numeric) input
            print("Error: Please enter a number (1-3).")

# Run main program only if file is executed directly
if __name__ == "__main__":
    main()
