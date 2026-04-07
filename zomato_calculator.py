"""
Zomato-Like Food Order System
Demonstrates real-time exception handling for user inputs
"""

import time


class ZomatoFoodOrder:
    def __init__(self):
        self.menu = {
            1: {"name": "Margherita Pizza", "price": 299},
            2: {"name": "Chicken Burger", "price": 149},
            3: {"name": "Veg Noodles", "price": 179},
            4: {"name": "Butter Chicken", "price": 349},
            5: {"name": "Gulab Jamun", "price": 89}
        }
        self.order_total = 0
        self.order_items = []

    def display_menu(self):
        """Display the restaurant menu"""
        print("\n" + "=" * 50)
        print("🍕 ZOMATO FOOD ORDERING SYSTEM 🍔")
        print("=" * 50)
        print(f"{'S.No':<6} {'Item Name':<20} {'Price (₹)':<10}")
        print("-" * 50)
        for sno, item in self.menu.items():
            print(f"{sno:<6} {item['name']:<20} ₹{item['price']:<10}")
        print("=" * 50)

    def take_order(self):
        """Take order from user with exception handling"""
        while True:
            try:
                print("\n📋 Enter the serial number of the item you want to order:")
                print("(Press 0 to finish ordering)")

                # Input for item number
                item_input = input("👉 Your choice: ").strip()

                # Check if user wants to finish
                if item_input == '0':
                    if not self.order_items:
                        raise ValueError("You haven't ordered anything yet!")
                    break

                # Validate numeric input
                if not item_input.isdigit():
                    raise ValueError("❌ Invalid input! Please enter a valid serial number.")

                item_no = int(item_input)

                # Check if item exists in menu
                if item_no not in self.menu:
                    raise KeyError(f"❌ Item #{item_no} not found in menu. Please choose from 1-5.")

                # Get quantity with validation
                quantity_input = input(f"Enter quantity for {self.menu[item_no]['name']}: ").strip()

                # Check for zero quantity
                if not quantity_input.isdigit():
                    raise ValueError("❌ Quantity must be a positive number!")

                quantity = int(quantity_input)

                if quantity == 0:
                    raise ZeroDivisionError("❌ Cannot order zero quantity! Please order at least 1 item.")

                if quantity < 0:
                    raise ValueError("❌ Quantity cannot be negative!")

                # Calculate item total
                item_price = self.menu[item_no]['price']
                item_total = item_price * quantity

                # Add to order
                self.order_items.append({
                    'name': self.menu[item_no]['name'],
                    'quantity': quantity,
                    'price': item_price,
                    'total': item_total
                })

                self.order_total += item_total
                print(f"✅ Added {quantity} x {self.menu[item_no]['name']} (₹{item_total})")

            except ZeroDivisionError as zde:
                print(zde)
                print("💡 Tip: Please enter a quantity greater than 0.")
                continue

            except ValueError as ve:
                print(ve)
                print("💡 Tip: Please enter numeric values only.")
                continue

            except KeyError as ke:
                print(ke)
                print("💡 Tip: Please select items from the menu (1-5).")
                continue

            except Exception as e:
                print(f"❌ An unexpected error occurred: {e}")
                print("💡 Please try again with valid inputs.")
                continue
            else:
                # This block executes only if no exception occurred
                print(f"🎉 Item added successfully! Current total: ₹{self.order_total}")
            finally:
                # This always executes
                print("-" * 40)

    def generate_bill(self):
        """Generate and display the final bill"""
        print("\n" + "=" * 50)
        print("🧾 ORDER BILL 🧾")
        print("=" * 50)

        if not self.order_items:
            print("No items ordered.")
            return

        print(f"{'Item Name':<20} {'Qty':<6} {'Price':<8} {'Total':<8}")
        print("-" * 50)

        for item in self.order_items:
            print(f"{item['name']:<20} {item['quantity']:<6} ₹{item['price']:<7} ₹{item['total']:<7}")

        print("-" * 50)
        print(f"{'TOTAL AMOUNT':<20} {'':<6} {'':<8} ₹{self.order_total:<7}")
        print("=" * 50)

        # Apply GST calculation
        try:
            gst = self.order_total * 0.18
            final_total = self.order_total + gst
            print(f"GST (18%):         ₹{gst:.2f}")
            print(f"Final Total:       ₹{final_total:.2f}")
            print("=" * 50)
        except Exception as e:
            print(f"Error calculating GST: {e}")

    def run(self):
        """Main execution method"""
        print("\n" + "🎉 WELCOME TO ZOMATO ORDER SYSTEM 🎉".center(50))
        print("Your favorite food, delivered with care!".center(50))

        self.display_menu()

        # Taking order with exception handling
        self.take_order()

        # Generate bill
        self.generate_bill()

        # Thank you message
        print("\n" + "🙏 THANK YOU FOR ORDERING WITH ZOMATO! 🙏".center(50))
        print("⭐ Rate us 5 stars on the app! ⭐".center(50))
        print("📱 Your order will be delivered in 30-40 minutes 📱".center(50))
        print("=" * 50)


def main():
    """Entry point of the application"""
    try:
        # Simulate system initialization
        print("Initializing Zomato Order System...")
        time.sleep(1)

        # Create order system instance
        zomato = ZomatoFoodOrder()
        zomato.run()

    except KeyboardInterrupt:
        print("\n\n⚠️ Order cancelled by user. Thank you for visiting!")

    except Exception as e:
        print(f"\n❌ System error: {e}")
        print("Please restart the application.")

    finally:
        print("\n✨ Have a great day! Visit again! ✨")


if __name__ == "__main__":
    main()