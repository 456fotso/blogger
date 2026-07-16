from django.contrib import admin
from django.urls import path, include  # Make sure 'include' is here

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('blog.urls')),  # This routes everything to your blog app
]