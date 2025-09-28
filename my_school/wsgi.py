
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

"""
WSGI config for my_school project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/3.2/howto/deployment/wsgi/
"""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'my_school.settings')

application = get_wsgi_application()


application = get_wsgi_application()
