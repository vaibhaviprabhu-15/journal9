import pytest
def product_details(name,product_id,quantity,price):
    result = (
        f"Product Name:{name}\n"
        f"Product ID:{product_id}\n"
        f"Quantity:{quantity}\n"
        f"Price:{price}"
    )
    return result
if __name__=="__main__":
    name="Laptop"
    product_id="P2002"
    quantity=10
    price=75000
    print(product_details(name,product_id,quantity,price))