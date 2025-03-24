import random
import string
import uuid
import environ
from django.utils.translation import gettext_lazy as _
from rest_framework.exceptions import ValidationError
from django.utils.text import slugify

env = environ.Env()

def generate_slug(name):
    return slugify(name)+str(random.randrange(0,100000,1))+str(random.randrange(0,100000,1))


def validate_uuid(uuid_string):
    try:
        uuid.UUID(uuid_string)
    except ValueError:
        raise ValidationError({
            'non_field_errors': _('Not a valid UUID')
        })
    
def generate_random_string(length=3):
    """Generate a random string of fixed length in lowercase for appending to slug."""
    letters = string.ascii_lowercase + string.digits  # Use lowercase letters
    return ''.join(random.choice(letters) for _ in range(length))