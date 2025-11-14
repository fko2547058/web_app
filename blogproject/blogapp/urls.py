from django.urls import path
from . import views

app_name = 'blogapp'

urlpatterns = [
    
     #path('' , views.IndexView.as_view(), name='index'),

    # 関数ベースビュー　
    # http(s)://ホスト名/以下のパスが''(無し)の場合
    # viewsモジュールのindex_view()関数を実行
    # URLパターン名は'index'

    path('' , views.IndexView.as_view(), name='index')
]