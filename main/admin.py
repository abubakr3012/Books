from django.contrib import admin
from .models import Author,Books,Returns

admin.site.register(Author)
admin.site.register(Books)
admin.site.register(Returns)