from write import generate_sales_invoice, generate_restock_invoice, save_products
from datetime import datetime

# ========== DISPLAY FUNCTION =============
def display_products(products):
    """Show all products in a formatted table."""
    """The table includes:
        - Product ID
        - Product Name
        - Brand
        - Quantity in stock
        - Selling Price (calculated as 200% markup of the cost price)
        - Country of Origin
    Args:
        products (dict): """
    
    # Header
    print("\n" + "*" * 110)
    print("ID\t       Product Name\t\tBrand\t\t   Quantity\t     Price\t     Country")
    print("*" * 110)
    
    # Loop through each product and display details
    for product_id, product in products.items():
        selling_price = product['cost_price'] * 2  # 200% markup
        print( product_id , "\t\t" ,
               product['name'] , "\t\t" ,
               product['brand'] , "\t\t" ,
               product['quantity'],"\t\t" ,
               selling_price , "\t\t" ,
               product['origin']
        )
    print("*" * 110)

# ========== VALIDATION ==========
def validate_phone(phone):
    """Check if phone is 10 digits and numeric"""
    return phone.isdigit() and len(phone) == 10 #returns boolean

# ========== SALES OPERATIONS ===============
def process_sale(products):
    """Handle product sales with 'Buy 3 Get 1 Free' logic.
    Purpose:
        - Handles a product sale with 'Buy 3 Get 1 Free' logic.
        - Updates product stock and generates a sales invoice.
        - Gives 10% discount when stock is not enough for free items
    Arguments:
        products (dict)
    """
    print("\n=== NEW SALE ===")
    
    # Input customer name
    customer_name = input("Customer Name: ")
        
    # Validate customer number
    phone_number = input("Phone Number: ")
    while not validate_phone(phone_number):
        print("Error: Phone must be 10 digits and numeric(e.g., 9841234567)")
        phone_number = input("Phone Number: ")
        
    # Initialize sale variables
    cart = []
    total_amount = 0 #before vat
    
    while True:
        display_products(products)
        try:
            # Product selection
            product_id = int(input("\nEnter Product ID (0 to finish): "))
            if product_id == 0:
                break
            if product_id not in products:
                print("Error: Invalid Product ID!")
                continue
                
            product = products[product_id]
            available= product['quantity']

            # Show product details
            print("\nProduct: " + product['name'] + " (" + product['brand'] + ")")
            print("In Stock: " + str(product['quantity']))
            print("Price (each): Rs. " + str(product['cost_price'] * 2))
            
            # Ask for quantity to purchase
            quantity = int(input("Quantity to buy: "))
            if quantity <= 0:
                print("Error: Quantity must be at least 1!")
                continue
            if quantity > available:
                print("Error: Only " + str(available) + " available!")
                continue
                
            selling_price = product['cost_price'] * 2
            discount_applied = False

            # Calculate free items if eligible
            if quantity >= 3:
                tentative_free_items = quantity // 3
                if quantity + tentative_free_items <= available:
                    free_items = tentative_free_items
                else:
                    # Not enough stock for free items
                    free_items = 0
                    discount_applied = True
                    print("Note: Not enough stock for free items — applying 10% discount.")
            else:
                free_items = 0  # Not eligible for offer

            total_taken = quantity + free_items

            # Update stock
            products[product_id]['quantity'] -= total_taken
            
            # Calculate item cost
            item_total = quantity * selling_price
            
            if discount_applied:
                item_total *= 0.9  # Apply 10% discount
                
            total_amount += item_total
            
            # Add item to cart
            cart.append({
                'name': product['name'],
                'brand': product['brand'],
                'quantity': quantity,
                'free_items': free_items,
                'price': selling_price,
                'total': item_total,
                'discount': discount_applied
            })
            print("\nAdded: " + str(quantity) + " " + product['name'] + " (+" + str(free_items) + " free)")
            
            if discount_applied:
                print("10% discount applied.")
            print("Subtotal: Rs. " + str(item_total))

        except ValueError:
            print("Error: Please enter a valid number!")
    
    if cart:
        vat = total_amount * 0.13
        grand_total = total_amount + vat

        # Generate invoice and save updates
        generate_sales_invoice(customer_name, phone_number, cart, total_amount, vat, grand_total)
        save_products(products)

        # Display final invoice
        print("\n\n========================== FINAL INVOICE  ==========================")
        print("\t\t\t\tAshlesha's WeCare Skincare Store")
        print("\t\t\t\tLokanthali, Bhaktapur, Nepal | Phone: 9848801802\n")
        print("-" * 70) 
        print("\t\t\t\t  SALES INVOICE")
        print("-" * 70)
        print("Customer: " + customer_name)
        print("Phone: " + phone_number)
        print("Date: " + str(datetime.now() ) )
        print("-" * 70)

        # Header
        header_product = "Product"
        header_brand = "Brand"
        header_qty = "Qty"
        header_free = "Free"
        header_price = "Price"
        header_total = "Total"
        print(header_product + "\t\t" + header_brand + "\t\t" + header_qty + "\t\t" + header_free + "\t" + header_price + "\t" + header_total)
        print("-" * 70)
        
        # Invoice item rows
        for item in cart:
            item_name_display = item['name']
            item_brand_display = item['brand']
            
            print(str(item_name_display) + "\t" + 
                  str(item_brand_display) + "\t" + 
                  str(item['quantity']) + "\t" + 
                  str(item['free_items']) + "\t" + 
                  str(item['price']) + "\t" + 
                  str(item['total'])
            )
        
        print("-" * 70)
        print("Subtotal:\t\t\t\t\t\tRs. " + str(total_amount))
        print("VAT (13%):\t\t\t\t\t\tRs. " + str(vat))
        print("Total (with VAT):\t\t\t\t\tRs. " + str(grand_total))
        print("-" * 70)
        print("Thank you for shopping with us!")
        print("=======================================")
        print("\nSale completed. Invoice also saved to file.")
                
    else:
        print("\nNo items were purchased.")

# =================== RESTOCK OPERATIONS ====================
def process_restock(products):
    """Handle adding new stock or new products.
    Purpose:
        - Manages restocking of inventory by either increasing existing product stock or adding new products.
    Arguments:
        products (dict)
    """
    print("\n=== RESTOCK PRODUCTS ===")
    supplier_name = input("Supplier Name: ")
    
    restock_items = []
    total_cost = 0
    
    while True:
        display_products(products)
        print("\nOptions:")
        print("1. Restock Existing Product")
        print("2. Add New Product")
        print("0. Finish Restocking")
        
        try:
            choice = int(input("Your Choice: "))
            if choice == 0:
                break
                
            if choice == 1:  # Restock existing product
                product_id = int(input("Product ID to restock: "))
                if product_id not in products:
                    print("Error: Invalid Product ID!")
                    continue
                    
                product = products[product_id]
                print("\nProduct: " + product['name'] + " (" + product['brand'] + ")")
                print("Current Stock: " + str(product['quantity']))
                print("Current Cost Price: Rs. " + str(product['cost_price']))
                
                # Ask quantity and (optional) new price
                add_quantity = int(input("Quantity to add: "))
                if add_quantity <= 0:
                    print("Error: Quantity must be at least 1!")
                    continue
                    
                new_price = input("New Cost Price (or Enter to keep Rs. " + str(product['cost_price']) + "): ")

                if new_price:
                    new_price = int(new_price)
                    if new_price <= 0:
                        print("Error: Price must be positive!")
                        continue
                    product['cost_price'] = new_price
                
                # Update quantity and cost
                product['quantity'] += add_quantity
                item_cost = add_quantity * product['cost_price']
                total_cost += item_cost
                
                # Track item
                restock_items.append({
                    'name': product['name'],
                    'brand': product['brand'],
                    'quantity': add_quantity,
                    'price': product['cost_price'],
                    'total': item_cost
                })
                
                print("\nAdded " + str(add_quantity) + " units to " + product['name'])
                print("Cost: Rs. " + str(item_cost))
                
            elif choice == 2:  # Add new product
                print("\nEnter New Product Details:")
                name = input("Product Name: ")
                brand = input("Brand: ")
                quantity = int(input("Quantity: "))
                cost_price = int(input("Cost Price: "))
                origin = input("Country of Origin: ")
                
                # Create new product ID
                new_id = max(products.keys()) + 1 if products else 1
                products[new_id] = {
                    'name': name,
                    'brand': brand,
                    'quantity': quantity,
                    'cost_price': cost_price,
                    'origin': origin
                }
                
                item_cost = quantity * cost_price
                total_cost += item_cost
                
                # Track new item
                restock_items.append({
                    'name': name,
                    'brand': brand,
                    'quantity': quantity,
                    'price': cost_price,
                    'total': item_cost
                })
                
                print("\nNew Product Added: " + name + " (" + brand + ")")
                print("Cost: Rs. " + str(item_cost))
             
            else:
                print("Error: Invalid choice!")
                
        except ValueError:
            print("Error: Please enter a valid number!")
    
    if restock_items:
        # Generate invoice and save updates
        generate_restock_invoice(supplier_name, restock_items, total_cost)
        save_products(products)
       
        # Display invoice
        print("\n\n================================ RESTOCK INVOICE ================================")
        print("\t\t\t\t Ashlesha's WeCare Skincare Store")
        print("\t\t\t\tLokanthali, Bhaktapur, Nepal | Phone: 9848801802\n")
        print("-" * 70)
        print("\t\t\t\t  RESTOCK INVOICE")
        print("-" * 70)
        print("Supplier: " + supplier_name)
        print("Date: " + str( datetime.now() ) )
        print("-" * 70)

        # Header
        header_product = "Product"
        header_brand = "Brand"
        header_qty = "Qty"
        header_price = "Cost/Unit" 
        header_total = "Total Cost"
       
        print(header_product + "\t\t" + header_brand + "\t\t" + header_qty + "\t" + header_price + "\t" + header_total)
        print("-" * 70)
        
        # Item rows
        for item in restock_items:
            item_name_display = item['name']
            item_brand_display = item['brand'] 

            print(str(item_name_display) + "\t" +
                  str(item_brand_display) + "\t" +
                  str(item['quantity']) + "\t" +
                  str(item['price']) + "\t\t" + 
                  str(item['total'])
            )
        
        print("-" * 70)
        print("TOTAL RESTOCK COST:\t\t\t\tRs. " + str(total_cost))
        print("-" * 70)
        print("======================================================================")
        print("\nRestock completed. Invoice also saved to file.")
        
    else:
        print("\nNo items were restocked.")
