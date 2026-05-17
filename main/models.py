from django.db import models
from django.contrib.auth.models import User

class Author(models.Model):
    name=models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Books(models.Model):
    title=models.CharField(max_length=30)
    author=models.ForeignKey(Author,on_delete=models.CASCADE)
    total_copies=models.PositiveIntegerField(default=1)
    given_copies=models.PositiveBigIntegerField(default=1)
    description=models.TextField()

    def __str__(self):
        return f'{self.title}:{self.author}'
    

class Returns(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    book=models.ForeignKey(Books,on_delete=models.CASCADE)
    given_at=models.DateTimeField(auto_now_add=True)
    returned_at=models.BooleanField(default=False)

    def __str__(self):
        return f'{self.user}:{self.book}'