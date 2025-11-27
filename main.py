from customer_factory import LeadCustomerFactory, RegularCustomerFactory, CustomerFactory
from typing import List, Dict, Any

def client_code(factory: CustomerFactory, **kwargs) -> None:
    """Client code that uses the customer factory to create and display customer information."""
    customer = factory.create_customer(**kwargs)
    customer.display_info()


if __name__ == "__main__":
    customer_data: List[Dict[str, Any]] = [
        {"customer_type": "lead", "name": "John Doe", "address": "123 Main St", "mobile_number": "555-1234"},
        {"customer_type": "regular", "name": "Jane Smith", "address": "456 Oak Ave", "mobile_number": "555-5678",
         "bill_id": "B1001", "bill_amount": 150.75},
        {"customer_type": "lead", "name": "Peter Jones", "address": "789 Pine Rd", "mobile_number": "555-9012"},
        {"customer_type": "regular", "name": "Alice Brown", "address": "101 Elm St", "mobile_number": "555-1111",
         "bill_id": "B1002", "bill_amount": 200.00},
        {"customer_type": "regular", "name": "Invalid Customer", "address": "Unknown", "mobile_number": "555-0000"}
    ]

    factory_map: Dict[str, CustomerFactory] = {
        "lead": LeadCustomerFactory(),
        "regular": RegularCustomerFactory()
    }

    for data in customer_data:
        customer_type = data.pop("customer_type")
        print(f"\nProcessing {customer_type.capitalize()} Customer:")
        factory = factory_map.get(customer_type)
        if factory:
            try:
                client_code(factory, **data)
            except ValueError as e:
                print(f"Error creating {customer_type} customer: {e}")
        else:
            print(f"Error: Unknown customer type '{customer_type}'")
