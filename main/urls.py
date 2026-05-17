from django.urls import path
from . import views

urlpatterns = [
    path('books/',views.books,name='books'),
    path('authors/',views.authors,name='authors'),
    path('returned_books/',views.returns,name='return_book'),

]
