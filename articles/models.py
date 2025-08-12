from django.db import models
from django.conf import settings
from django.urls import reverse
from django.contrib.auth import get_user_model


class Article(models.Model):
    title = models.CharField(max_length=50,verbose_name="Başlık")
    body=models.TextField(verbose_name="Metin")
    date=models.DateField(auto_now_add=True,verbose_name="Tarih")
    from django.contrib.auth import get_user_model

    author = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, verbose_name="Yazar")

    def __str__(self):
        return self.title
    def get_user_model(self):
        return reverse ("article_detail",args=[str(self.id)])
    


