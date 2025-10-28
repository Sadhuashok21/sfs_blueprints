import random, string
from .models import TotalActivity

def format_views(count):
    if count >= 1_000_000:
        return f"{count/1_000_000:.1f}M"
    elif count >= 1_000:
        return f"{count/1_000:.1f}K"
    else:
        return str(count)


def unique_id():
    characters = string.ascii_uppercase + string.digits

    random_string = ''.join(random.choices(characters, k=20))

    return random_string

def insert_id(id):
    insert = TotalActivity.objects.create()

    return "success"