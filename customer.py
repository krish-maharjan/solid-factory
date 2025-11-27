from abc import ABC, abstractmethod
from typing import Any
from fields import COMMON_CUSTOMER_FIELDS, REGULAR_CUSTOMER_ADDITIONAL_FIELDS

class Customer(ABC):
    """Abstract base class for customers."""

    def __init__(self, **kwargs: Any):
        """
        Initializes a new Customer instance.
        """
        for field in COMMON_CUSTOMER_FIELDS:
            setattr(self, field, kwargs.get(field))

    @abstractmethod
    def display_info(self) -> None:
        """
        Displays customer information.
        """

class LeadCustomer(Customer):
    """Represents a lead customer."""

    def __init__(self, **kwargs: Any):
        """
        Initializes a new LeadCustomer instance.
        """
        super().__init__(**kwargs)

    def display_info(self) -> None:
        """
        Displays lead customer information.
        """
        print(f"Lead Customer: {self.name}, Address: {self.address}, Mobile: {self.mobile_number}")

class RegularCustomer(Customer):
    """Represents a regular customer."""

    def __init__(self, **kwargs: Any):
        """
        Initializes a new RegularCustomer instance.
        """
        super().__init__(**kwargs)
        for field in REGULAR_CUSTOMER_ADDITIONAL_FIELDS:
            setattr(self, field, kwargs.get(field))

    def display_info(self) -> None:
        """
        Displays regular customer information.
        """
        print(f"Regular Customer: {self.name}, Address: {self.address}, Mobile: {self.mobile_number}, "
              f"Bill ID: {self.bill_id}, Bill Amount: {self.bill_amount}")
