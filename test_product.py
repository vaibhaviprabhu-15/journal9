from product import product_details
def test_product_details():
    expected_output=(
        "Product Name:Laptop\n"
        "Product ID:P2002\n"
        "Quantity:10\n"
        "Price:75000"
    )
    assert product_details("Laptop", "P2002", 10, 75000)==expected_output