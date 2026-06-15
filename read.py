# ========== PRODUCT DATA MANAGEMENT ==========
def load_products():
    """Load products from file into a dictionary."""
    """
    Reads product data from 'product_wholesale_system.txt' and loads it into a dictionary.
    Each line in the file should follow this format:
        Product Name, Brand, Quantity, Cost Price, Country
     Returns:
        dict: A dictionary where each key is a unique product ID (starting from 1),
        and each value is a dictionary with keys: 'name', 'brand', 'quantity', 
        'cost_price', and 'origin'.
    Example:
        {
            1: {'name': 'Vitamin C Serum', 'brand': 'Garnier', 'quantity': 200,
                'cost_price': 1000, 'origin': 'France'},
            ...
        }
    Handles file not found and formatting errors gracefully.
    """
    # Initialize an empty dictionary to store product data
    products = {}
    try:
        # Attempt to open the product data file in read mode
        file = open("product_wholesale_system.txt", "r")
        # Start product IDs from 1
        product_id = 1
        # Process each line in the file
        for line in file:
            # Split the line by commas to get individual data elements
            line_data = line.split(",")
            # Check if the line has at least 5 elements (for all required fields)
            if len(line_data) >= 5:
                # Add product to dictionary with auto-incremented ID as key
                products[product_id] = {
                    'name': line_data[0],        # First element is product name
                    'brand': line_data[1],       # Second element is brand
                    'quantity': int(line_data[2]),  # Third element converted to integer (quantity)
                    'cost_price': int(line_data[3]), # Fourth element converted to integer (price)
                    'origin': line_data[4]       # Fifth element is country of origin
                }
                # Increment product ID for next product
                product_id += 1
        # Close the file after reading all lines
        file.close()
    except FileNotFoundError:
        # Handle case where the product file doesn't exist
        print("Error: Product file not found. Starting with empty inventory.")
    except Exception as error:
        # Handle any other unexpected errors during file processing
        print("Error loading products: " + str(error))
    # Return the products dictionary (empty if errors occurred)
    return products
