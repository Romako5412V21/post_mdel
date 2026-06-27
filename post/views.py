from django.shortcuts import render
from .models import Post
# Create your views here.
def post_list(reguest):
    posts = Post.objects.all()
    context = {"posts":posts}
    return render(reguest,"post_list.html",context)