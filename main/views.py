from django.shortcuts import render,redirect,get_object_or_404
from .models import Returns,Author,Books
from django.db.models import Q,Max,Min,Count
from django.contrib.auth.decorators import login_required

@login_required
def books(request):
    q=request.GET.get('q','').strip()
    book=Books.objects.select_related('author')

    if q:
        book=book.filter(
            Q(title__icontains=q)|
            Q(author__name__icontains=q)
        )
    stats=book.aggregate(
        book_cnt=Count('id'),
        most_book=Max('total_copies'),
        least_book=Min('total_copies')
    )

    return render(request,'books/book.html',{"books":book,'stats':stats})


@login_required
def authors(request):
    q=request.GET.get('q','').strip()
    author=Author.objects.all()

    if q:
        author=author.filter(
            Q(name__icontains=q)
        )

    return render(request,'books/author.html',{"authors":author})

@login_required
def returns(request):
    q=request.GET.get('q','').strip()
    returns=Returns.objects.select_related('user','book')

    if q:
        returns=returns.filter(
            Q(user__username__icontains=q)|
            Q(book__title__icontains=q)
        )
    stats=returns.aggregate(
        user_cnt=Count('id'),
        most_user=Max('given_at')
    )

    return render(request,'books/returns.html',{"returns":returns,'stats':stats})
