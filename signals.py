import threading
from django.dispatch import Signal, receiver
from django.db.models.signals import post_save
from django.db import transaction
from .models import Student

# Question 1 and 2
my_signal = Signal()

@receiver(my_signal)
def test_receiver(sender, **kwargs):
    print("Receiver thread:", threading.get_ident())


# Question 3
@receiver(post_save, sender=Student)
def test_transaction(sender, instance, **kwargs):
    print("Inside transaction:",
          transaction.get_connection().in_atomic_block)