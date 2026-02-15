from django.contrib import admin
from django.urls import include, path
from polls import views # Import views to handle the root URL

urlpatterns = [
    # Route for the home page - updated to use the class-based view
    path('', views.IndexView.as_view(), name='home'),
    
    # Route for the polls app
    path('polls/', include('polls.urls')),
    
    # Route for the admin site
    path('admin/', admin.site.urls),
]