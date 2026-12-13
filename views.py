import threading
from django.http import HttpResponse
from django.db import transaction
from .models import Student
from .signals import my_signal
from .rectangle import Rectangle


def test_signals(request):

    print("Caller thread:", threading.get_ident())

    my_signal.send(sender=None)

    print("\nSaving student without atomic:")
    Student.objects.create(name="Varsha")

    print("\nSaving student with atomic:")
    with transaction.atomic():
        Student.objects.create(name="Test Student")

    return HttpResponse("Django Signals Tested Successfully!")

def test_rectangle(request):
    r = Rectangle(10, 5)

    result = list(r)

    return HttpResponse(str(result))