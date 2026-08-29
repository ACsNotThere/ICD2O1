"""""""""
The restaurant menu file in Python. 
"""""""""

# The time module is used to delay prints so that large chunks of text aren't
# displayed at a near instantaneous rate (ex. menu and receipt)

import time

# All global variables for the menu are included here

items = {
    "Truffle Fries": 13.99,
    "Chicken Wings & Ranch Dip": 15.49,
    "Garlic Bread": 9.99,
    "Beef Burger": 18.49,
    "Mushroom Pizza": 20.99,
    "Filet Mignon": 41.99,
    "Rose-Sauced Ravioli": 19.99,
    "Tomato-Sauced Risotto": 20.49,
    "12Pc California Rolls": 27.49,
    "Creme Brulee": 12.49
}

orders = {}

tip_percentages = [10, 15, 20]
items_arr = list(items.keys())

total_cost = 0.00
tip_percent = 0

tip_asked = False


# The main function of the menu script that runs most of the menu

def main():
    print_menu()
    item_order()
    print_order()
    change_order_ask()
    get_payment()


# Each function below are print functions for the console

def print_order():
    global tip_percent
    global tip_asked
    if orders:
        global total_cost
        sub_total = 0
        dashed_line_count = 35

        print("Here is your order:\n")
        time.sleep(1.5)
        print("=" * 16 + "\n Forsaken Foods\n" + "=" * 16)
        time.sleep(1)
        print("Items:")
        time.sleep(1)
        for item in orders:
            listed_item = (f"{item} (${items[item]}) x{orders[item]} "
                           f"- ${(items[item] * orders[item]):.2f}")
            print(listed_item)
            sub_total += orders[item] * items.get(item)
            time.sleep(0.5)
            dashed_line_count = max(dashed_line_count, len(listed_item) + 5)
        print('-' * dashed_line_count)
        print(f"Sub-total: ${sub_total:.2f}")
        print(f"Tax (13% HST): ${(sub_total * 0.13):.2f}")

        if tip_asked:
            print(f"Tip ({tip_percent}%): ${(sub_total * tip_percent / 100):.2f}")

        total_cost = float(f"{(sub_total * (1.13 + tip_percent / 100)):.2f}")
        print(f"Total: ${total_cost:.2f}\n")

        if not tip_asked:
            tip_ask()
        return None
    else:
        print("You don't have anything ordered."
              "\nPlease retry your order."
              "\n\nHere is the menu again:")
        print_menu()
        item_order()
        return print_order()


def print_menu():
    time.sleep(1)
    item_number = 0

    for item in items:
        print(f"{item_number + 1}. {item} - ${items.get(item):.2f}")
        item_number += 1
        time.sleep(0.25)


# Each function below are helper functions that serve different purposes

# Order functions ask the user what they want
# (ex. initial item order, modifying items)
# Ask functions give users a yes/no question about different parts of their order
# (ex. tip, changing order)
# Getter functions get a certain value from the user 
# (ex. quantity, card company, cash amount/card PIN, payment, etc.)
# Setter functions set values to what the user wants
# (ex. changing quantity of an item in add_or_remove function)

def item_order():
    print("\nWhat would you like to order?"
          "\n(Type the exact item or its number, 'Done' to exit)")

    order = ""

    while order.lower() != "done":
        order = input()

        if (order.title() in orders or
                (order.isdecimal() and 1 <= int(order) <= len(items)) and
                items_arr[int(order) - 1] in orders):
            print("This item already exists!"
                  "\nPlease try again:")
        elif (order.title() in items or
              (order.isdecimal() and 1 <= int(order) <= len(items))):
            print("How much of this item would you like?")
            if order.title() in items:
                orders[order.title()] = get_quantity(False)
            else:
                orders[items_arr[int(order) - 1]] = get_quantity(False)
            print("Want anything else? ('Done' to exit)")
        elif order.lower() != "done":
            print("This item does not exist!"
                  "\nPlease try again:")


# The get_quantity function is used for both initial orders and modified orders
# Zero inclusive is dedicated for the case in which
# the user can request the removal of an item in an order

def get_quantity(zero_inclusive):
    try:
        amount = int(input())

        if amount > 0 and not zero_inclusive:
            return amount
        elif amount >= 0 and zero_inclusive:
            return amount
        elif amount <= 0 and not zero_inclusive:
            print("You must order 1 or more items!"
                  "\nPlease try again: ")
            return get_quantity(zero_inclusive)
        else:
            print("You must ask for '0' or more of this item!"
                  "\nPlease try again: ")
            return get_quantity(zero_inclusive)
    except ValueError:
        print("Invalid amount!\nPlease try again:")
        return get_quantity(zero_inclusive)


def tip_order():
    tip = input()

    if (tip[len(tip) - 1] == "%" and tip[:len(tip) - 1].isdecimal() and
            int(tip[:len(tip) - 1]) in tip_percentages):
        return int(tip[:len(tip) - 1])
    else:
        print("Your tip is not a valid tip option (10%, 15% or 20%)."
              "\nPlease try again (% sign is needed): ")
        return tip_order()


def tip_ask():
    global tip_percent
    global tip_asked

    print("Would you like to add a tip? (Y/N): ")

    tip_input = input()

    if tip_input.lower() == "y" or tip_input.lower() == "yes":
        print("How much would you like to tip? (10%, 15% or 20%)"
              "\n(% sign is needed)")
        tip_percent = tip_order()
        print("Your receipt will now be reprinted.\n")
        tip_asked = True
        print_order()
        return None
    elif tip_input.lower() == "n" or tip_input.lower() == "no":
        print("Your receipt will now be reprinted.\n")
        tip_asked = True
        print_order()
        return None
    else:
        print("You must answer 'Y' or 'N'.\nPlease try again.")
        return tip_ask()


def change_order_ask():
    print("Would you like to make any changes to your order? (Y/N)")

    change = input()

    if change.lower() == "y" or change.lower() == "yes":
        print("Here is the menu again: ")
        print_menu()
        print()  # Blank line print
        order_modify()
        if orders:
            print("Your receipt will now be reprinted.\n")
        print_order()
        return None
    elif change.lower() == "n" or change.lower() == "no":
        print()  # Blank line print
        return None
    else:
        print("You must answer 'Y' or 'N'.\nPlease try again.")
        return change_order_ask()


def order_modify():
    print("What would you like to change/add?"
          "\n('Done' to exit)")

    changed = ""

    while changed.lower() != "done":
        changed = input()

        if (changed.title() in orders or
            (changed.isdecimal() and 1 <= int(changed) <= len(items) and
                items_arr[int(changed) - 1] in orders)):
            if changed.title() in orders:
                add_or_remove(changed.title())
            else:
                add_or_remove(items_arr[int(changed) - 1])
            print("Anything else?\n('Done' to exit)")
        elif (changed.title() in items or
                (changed.isdecimal() and 1 <= int(changed) <= len(items))):
            print("How much would you like to order?")
            if changed.title() in items:
                orders[changed.title()] = get_quantity(False)
            else:
                orders[items_arr[int(changed) - 1]] = get_quantity(False)
            print("Anything else?\n('Done' to exit)")
        elif changed.lower() != "done":
            print("That item does not exist. Please try again.")
            return order_modify()
    return None


def add_or_remove(item):
    print("How much of this item would you like?"
          "\n(Input '0' if you want to completely remove this item)")

    orders[item] = get_quantity(True)

    if orders[item] == 0:
        del orders[item]
    elif orders[item] < 0:
        print("You must input a quantity greater than or equal to 0. Please try again.")
        return add_or_remove(item)
    return None


def get_payment():
    print("How would you like to pay? "
          "We accept cash and card payment (Cash/Card)."
          "\nFor cards, we accept Visa, Mastercard and American express.")

    payment = input()

    if payment.lower() == "cash":
        get_payment_method(True)
        return None
    elif payment.lower() == "card":
        get_payment_method(False)
        return None
    else:
        print("Sorry, either that payment does not exist, or we do not accept it. "
              "Please try again.")
        return get_payment()


def get_payment_method(is_cash):
    if is_cash:
        print("How much cash will you pay? ($ sign needed)")
        get_payment_amount(True)
    else:
        print("What type of card will you pay with? "
              "(Visa, Mastercard or American Express)")
        get_card_company()
        get_payment_amount(False)


def get_payment_amount(is_cash):
    pay = input().replace(" ", "")

    if is_cash and str(pay[0]) == "$":
        try:
            pay = float(pay[1:len(pay)])
        except ValueError:
            print("Your payment amount does not work."
                  "\nPlease try again.")
            return get_payment_amount(is_cash)
        if pay >= total_cost:
            print(f"Your change will be "
                  f"${(pay - total_cost):.2f}.")
            return None
        else:
            print("Your payment amount is insufficient."
                  "\nPlease try again.")
            return get_payment_amount(is_cash)
    elif not is_cash and pay.isdecimal() and len(str(pay)) == 4:
        print("Accepted!")
        return None
    elif is_cash:
        print("Your payment amount does not work."
              "\nPlease try again. (Remember to put the $ sign in the amount)")
        return get_payment_amount(is_cash)
    else:
        print("This PIN does not work. Please try again.")
        return get_payment_amount(is_cash)


def get_card_company():
    card = input()
    if (card.lower() == "visa" or card.lower() == "mastercard" or
            card.lower() == "american express" or card.lower() == "amex"):
        print("Please provide your 4-digit card PIN: ")
        return None
    else:
        print("This card company either does not exist or is not an accepted card company. "
              "Please try again.")
        return get_card_company()


# The menu is run with a call to the main function and is displayed in the console

print("Welcome to Forsaken Foods!\n\nHere is the menu:")
main()
print("Thank you for coming to Forsaken Foods!")
