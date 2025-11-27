from abc import ABC, abstractmethod
from typing import Any, Optional
from customer import Customer, LeadCustomer, RegularCustomer

class CustomerFactory(ABC):
    """Abstract base class for creating customer objects."""

    @abstractmethod
    def create_customer(self, name: str, address: str, mobile_number: str, **kwargs) -> Customer:
        """
        Abstract method to create a customer.
        """

class LeadCustomerFactory(CustomerFactory):
    """Factory for creating LeadCustomer objects."""

    def create_customer(self, **kwargs: Any) -> LeadCustomer:
        """
        Creates a LeadCustomer instance.
        """
        return LeadCustomer(**kwargs)

class RegularCustomerFactory(CustomerFactory):
    """Factory for creating RegularCustomer objects."""

    def create_customer(self, **kwargs: Any) -> RegularCustomer:
        """
        Creates a RegularCustomer instance.
        """
        bill_id = kwargs.get('bill_id')
        bill_amount = kwargs.get('bill_amount')
        if bill_id is None or bill_amount is None:
            raise ValueError("bill_id and bill_amount are required for RegularCustomer")
        return RegularCustomer(**kwargs)
