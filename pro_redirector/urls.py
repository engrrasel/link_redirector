from django.contrib import admin
from django.urls import path, re_path
from app_link.views import create_redirect, redirect_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('create/', create_redirect, name='create_redirect'),   # ফর্ম পেজ
    # catch-all: এটা সর্বশেষ রাখতে হবে যাতে create/ ইত্যাদি ওভাররাইট না করে
    re_path(r'^(?P<path>.*)$', redirect_view),
]
