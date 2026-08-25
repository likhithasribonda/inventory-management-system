from db import connection


def show_menu():
    print("\n================================")
    print("    INVENTORY MANAGEMENT SYSTEM")
    print("================================")
    print("1. View Products")
    print("2. Add Product")
    print("3. Update Product")
    print("4. Delete Product")
    print("5. Add Purchase")
    print("6. Record Sale")
    print("7. View Suppliers")
    print("8. Exit")


while True:
    show_menu()

    choice = input("Enter your choice: ")

    # OPTION 1 - VIEW PRODUCTS
    if choice == "1":
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM products")

        products = cursor.fetchall()

        print("\n----------- PRODUCTS -----------")

        for product in products:
            print(
                f"ID: {product[0]} | "
                f"Name: {product[1]} | "
                f"Category: {product[2]} | "
                f"Price: ₹{product[4]} | "
                f"Quantity: {product[5]}"
            )

        cursor.close()

    # OPTION 2 - ADD PRODUCT
    elif choice == "2":
        product_name = input("Enter product name: ")
        category = input("Enter category: ")
        supplier = input("Enter supplier: ")
        price = float(input("Enter price: "))
        quantity = int(input("Enter quantity: "))
        reorder_level = int(input("Enter reorder level: "))

        cursor = connection.cursor()

        query = """
        INSERT INTO products
        (product_name, category, supplier, price, quantity, reorder_level)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (
            product_name,
            category,
            supplier,
            price,
            quantity,
            reorder_level
        )

        cursor.execute(query, values)
        connection.commit()

        print("Product added successfully!")

        cursor.close()

    # OPTION 3 - UPDATE PRODUCT
    elif choice == "3":
        product_id = int(input("Enter product ID to update: "))

        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM products WHERE product_id = %s",
            (product_id,)
        )

        product = cursor.fetchone()

        if product:
            print("\nProduct found!")
            print(f"Current Name: {product[1]}")
            print(f"Current Category: {product[2]}")
            print(f"Current Supplier: {product[3]}")
            print(f"Current Price: ₹{product[4]}")
            print(f"Current Quantity: {product[5]}")
            print(f"Current Reorder Level: {product[6]}")

            product_name = input("Enter new product name: ")
            category = input("Enter new category: ")
            supplier = input("Enter new supplier: ")
            price = float(input("Enter new price: "))
            quantity = int(input("Enter new quantity: "))
            reorder_level = int(input("Enter new reorder level: "))

            query = """
            UPDATE products
            SET product_name = %s,
                category = %s,
                supplier = %s,
                price = %s,
                quantity = %s,
                reorder_level = %s
            WHERE product_id = %s
            """

            values = (
                product_name,
                category,
                supplier,
                price,
                quantity,
                reorder_level,
                product_id
            )

            cursor.execute(query, values)
            connection.commit()

            print("Product updated successfully!")

        else:
            print("Product not found!")

        cursor.close()

    # OPTION 4 - DELETE PRODUCT
    elif choice == "4":
        product_id = int(input("Enter product ID to delete: "))

        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM products WHERE product_id = %s",
            (product_id,)
        )

        product = cursor.fetchone()

        if product:
            print("\nProduct found!")
            print(f"ID: {product[0]}")
            print(f"Name: {product[1]}")
            print(f"Category: {product[2]}")
            print(f"Price: ₹{product[4]}")
            print(f"Quantity: {product[5]}")

            confirm = input(
                "Are you sure you want to delete this product? (yes/no): "
            )

            if confirm.lower() == "yes":
                cursor.execute(
                    "DELETE FROM products WHERE product_id = %s",
                    (product_id,)
                )

                connection.commit()

                print("Product deleted successfully!")

            else:
                print("Delete operation cancelled.")

        else:
            print("Product not found!")

        cursor.close()

    # OPTION 5 - ADD PURCHASE
    elif choice == "5":
        product_id = int(input("Enter product ID: "))
        supplier_id = int(input("Enter supplier ID: "))
        quantity_purchased = int(input("Enter quantity purchased: "))
        purchase_price = float(input("Enter purchase price: "))

        cursor = connection.cursor()

        # Check whether product exists
        cursor.execute(
            "SELECT * FROM products WHERE product_id = %s",
            (product_id,)
        )

        product = cursor.fetchone()

        if product:
            # Check whether supplier exists
            cursor.execute(
                "SELECT * FROM suppliers WHERE supplier_id = %s",
                (supplier_id,)
            )

            supplier = cursor.fetchone()

            if supplier:
                # Insert purchase
                query = """
                INSERT INTO purchases
                (product_id, supplier_id, quantity_purchased, purchase_price)
                VALUES (%s, %s, %s, %s)
                """

                values = (
                    product_id,
                    supplier_id,
                    quantity_purchased,
                    purchase_price
                )

                cursor.execute(query, values)

                # Increase product quantity
                update_query = """
                UPDATE products
                SET quantity = quantity + %s
                WHERE product_id = %s
                """

                cursor.execute(
                    update_query,
                    (quantity_purchased, product_id)
                )

                connection.commit()

                print("Purchase added successfully!")
                print("Product quantity updated successfully!")

            else:
                print("Supplier not found!")

        else:
            print("Product not found!")

        cursor.close()

    # OPTION 6 - RECORD SALE
        # OPTION 6 - RECORD SALE
    elif choice == "6":
        product_id = int(input("Enter product ID: "))
        quantity_sold = int(input("Enter quantity sold: "))

        cursor = connection.cursor()

        # Check whether product exists
        cursor.execute(
            "SELECT * FROM products WHERE product_id = %s",
            (product_id,)
        )

        product = cursor.fetchone()

        if product:
            current_quantity = product[5]
            price = product[4]

            print(f"Product: {product[1]}")
            print(f"Available Quantity: {current_quantity}")
            print(f"Price: ₹{price}")

            if quantity_sold <= current_quantity:
                total_amount = price * quantity_sold

                # Insert sale
                query = """
                INSERT INTO sales
                (product_id, quantity_sold, total_amount)
                VALUES (%s, %s, %s)
                """

                values = (
                    product_id,
                    quantity_sold,
                    total_amount
                )

                cursor.execute(query, values)

                # Reduce product quantity
                update_query = """
                UPDATE products
                SET quantity = quantity - %s
                WHERE product_id = %s
                """

                cursor.execute(
                    update_query,
                    (quantity_sold, product_id)
                )

                connection.commit()

                print("Sale recorded successfully!")
                print(f"Total Amount: ₹{total_amount}")

            else:
                print("Insufficient stock!")

        else:
            print("Product not found!")

        cursor.close()

    # OPTION 7 - VIEW SUPPLIERS
        # OPTION 7 - VIEW SUPPLIERS
    elif choice == "7":
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM suppliers")

        suppliers = cursor.fetchall()

        print("\n----------- SUPPLIERS -----------")

        for supplier in suppliers:
            print(
                f"ID: {supplier[0]} | "
                f"Name: {supplier[1]} | "
                f"Contact Person: {supplier[2]} | "
                f"Phone: {supplier[3]} | "
                f"Email: {supplier[4]} | "
                f"Address: {supplier[5]}"
            )

        cursor.close()

    # OPTION 8 - EXIT
    elif choice == "8":
        print("Thank you for using Inventory Management System!")
        break

    else:
        print("Invalid choice. Please try again.")