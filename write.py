from datetime import datetime

def save_products(products):
    """Save product data back to the file."""
    """the for loop iterates through each key-value pair in the products dictionary.
    product_id is the key (an integer 1, 2, 3,).
    product is the value, which is itself a dictionary containing product details
    inside the loop, it writes the product details to the file as a comma-separated string
    """
    try:
        # Open the product file in write mode (will create or overwrite)
        file = open("product_wholesale_system.txt", "w")
        
        # Iterate through all products in the dictionary
        for product_id, product in products.items():
            # Write each product's details as a comma-separated line
            file.write(
                product['name'] + "," +               # Product name
                product['brand'] + "," +             # Brand name
                str(product['quantity']) + "," +    # Quantity (converted to string)
                str(product['cost_price']) + "," +   # Cost price (converted to string)
                product['origin'] + "\n"            # Country of origin with newline
            )
        # Close the file after writing all products
        file.close()
        
    except FileNotFoundError:
        print("Error: Invalid file path")
    except Exception as error:
        print("Error saving products:"+str(error))

def generate_sales_invoice(customer_name, phone_number, cart, total_amount, vat, grand_total):
    """Generates and saves a sales invoice file with customer and purchase details.
    Args:
        customer_name (str): Customer's name.
        phone_number (str): Customer's phone number.
        cart (list): List of items in the cart, each with 'name', 'brand', 'quantity', 'free_items', 'price', and 'total'.
        total_amount (float): Total amount of the purchase.
    Saves the invoice as a text file with a timestamped filename.
    Purpose:Generates a sales invoice file with customer and cart details.
    Usage: Takes customer information, cart items, and total amount and Saves the invoice as a timestamped text file.
    """
    try:
        # Create a timestamp for unique filename
        timestamp = str(datetime.now()).replace(" ", "_").replace(":", "-")
        filename = "sales_invoice_" + str(timestamp) + ".txt"
        
        # Open the invoice file for writing
        file = open(filename, "w")
        
        # Write store header information
        file.write("\t\t\t\tAshlesha's WeCare Skincare Store\n")
        file.write("\t\t\t\tLokanthali, Bhaktapur, Nepal | Phone: 9848801802\n\n")
        file.write("-" * 70 + "\n")
        file.write("\t\t\tSALES INVOICE\n")
        file.write("-" * 70 + "\n")
        
        # Write customer details
        file.write("Customer: " + customer_name + "\n")
        file.write("Phone: " + phone_number + "\n")
        file.write("Date: " + str(datetime.now()) + "\n")
        file.write("-" * 70 + "\n")
        
        # Write column headers for products
        file.write("Product\t\tBrand\tQty\t\tFree\t\tPrice\t\tTotal\n")
        file.write("-" * 70 + "\n")

        # Write each item in the cart
        for item in cart:
            file.write(
                item['name'] + "\t" +       # Product name 
                item['brand'] + "\t" +      # Brand name 
                str(item['quantity']) + "\t" +   # Quantity
                str(item['free_items']) + "\t" + # Free items (if any)
                str(item['price']) + "\t" +      # Unit price
                str(item['total']) + "\n"        # Line total
            )
        
        # Write footer with totals
        file.write("-" * 70 + "\n")
        file.write("Subtotal:\t\t\t\t\t\tRs. " + str(total_amount) + "\n")
        file.write("VAT (13%):\t\t\t\t\t\tRs. " + str(vat) + "\n")
        file.write("Total (with VAT):\t\t\t\t\tRs. " + str(grand_total) + "\n")
        file.write("-" * 70 + "\n")
        file.write("Thank you for shopping with us!\n")
        
        file.close() # Close the file

        print("\nInvoice saved as: " + filename) # Print confirmation message
    except Exception as error:
        print(f"Error generating invoice:"+ str(error))

def generate_restock_invoice(supplier_name, restock_items, total_cost):
    """Generate a restock invoice file.
    Purpose:
        - Creates a restock invoice file with supplier and product details.
    Arguments:
        supplier_name (str)
        restock_items (list): List of dictionaries containing restocked item details 
                              ('name', 'brand', 'quantity', 'price', 'total').
        total_cost (float): Total cost of the restocked items.
    Functionality:
        - Generates a text invoice including supplier name, date, and product details.
        - Calculates and displays total cost.
        - Saves the invoice in a uniquely named file (based on timestamp).
    """
    try:
        # Create timestamp for unique filename
        timestamp = str(datetime.now()).replace(" ", "_").replace(":", "-")
        filename = "restock_invoice_" + timestamp+ ".txt"
        
        # Open the restock invoice file
        file = open(filename, "w")
        
        # Write store header information
        file.write("\t\t\t\t Ashlesha's WeCare Skincare Store\n")
        file.write("\t\t\t\tLokanthali, Bhaktapur, Nepal | Phone: 9848801802\n\n")
        file.write("-" * 70 + "\n")
        file.write("\t\t\tRESTOCK INVOICE\n")
        file.write("-" * 70 + "\n")
        
        # Write supplier information
        file.write("Supplier: " + supplier_name + "\n")
        file.write("Date: " + str(datetime.now()) + "\n")
        file.write("-" * 70 + "\n")
        
        # Write column headers for restocked items
        file.write("Product\t\tBrand\tQty\tPrice\tTotal\n")
        file.write("-" * 70 + "\n")
        
        # Write each restocked item
        for item in restock_items:
            file.write(
                item['name']+ "\t" +             # Product name
                item['brand'] + "\t" +           # Brand name
                str(item['quantity']) + "\t" +  # Quantity
                str(item['price']) + "\t" +     # Unit price
                str(item['total']) + "\n"       # Line total
            )

        # Write footer with total cost
        file.write("-" * 70 + "\n")
        file.write("TOTAL COST:\t\t\t\tRs. " + str(total_cost) + "\n")
        file.write("-" * 70 + "\n")
        
        # Close the file
        file.close()
        
        # Print confirmation message
        print("\nRestock invoice saved as: " + filename)
    except Exception as error:
        print("Error generating restock invoice:"+ str(error))
