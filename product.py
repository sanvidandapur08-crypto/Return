
# Product Return Eligibility Application

def check_return_eligibility(days):
    if days >= 0 and days <= 7:
        return "Eligible for Return"
    else:
        return "Not Eligible for Return"


if __name__ == "__main__":

    name = input("Enter customer name: ")
    product = input("Enter product name: ")
    days = int(input("Enter days since delivery: "))

    status = check_return_eligibility(days)

    print("\n--- Product Return Details ---")
    print("Customer Name:", name)
    print("Product Name:", product)
    print("Days Since Delivery:", days)
    print("Return Status:", status)
