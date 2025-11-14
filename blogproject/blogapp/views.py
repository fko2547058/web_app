from django.shortcuts import render
from django.views.generic.base import TemplateView
# from .moduls impport BlogPost

# Create your views here.


# クラスベースビュー
class IndexView(TemplateView):
    template_name = 'blogapp/index.html'
    # pueryset = BlogPost.objects.order_by('-posted_at)