from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass(frozen=True)
class Transaction:
    """One mobile money transaction.

    Money uses Decimal, never float, to avoid rounding errors
    (a good design decision to mention in your README).
    """
    timestamp: datetime
    type: str          # e.g. CASH_IN, CASH_OUT, AIRTIME, TRANSFER_SENT, BILL_PAYMENT
    description: str
    amount: Decimal
    balance: Decimal
