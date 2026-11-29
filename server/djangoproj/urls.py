from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf.urls.static import static
from django.conf import settings
from djangoapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('djangoapp/', include('djangoapp.urls')),
    path('', TemplateView.as_view(template_name="Home.html")),
    path('about', TemplateView.as_view(template_name="About.html")),
    path('contact', TemplateView.as_view(template_name="Contact.html")),
    path('dealers', views.get_dealerships, name='dealers'),
    path('dealer/<int:dealer_id>', views.dealer_details, name='dealer_details'),
    path('dealers/state/<str:state>', views.get_dealers_by_state, name='dealers_by_state'),
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)