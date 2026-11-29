# Uncomment the imports before you add the code
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from . import views

app_name = 'djangoapp'
urlpatterns = [
    path('login', views.login_user, name='login'),
    path('logout', views.logout_request, name='logout'),
    # # path for registration

    # path for login
    # path(route='login', view=views.login_user, name='login'),

    path('dealer/<int:dealer_id>', views.get_dealer_api, name='dealer_api'),
    path('get_cars', views.get_cars, name='get_cars'),
    path('add_review', views.add_review, name='add_review'),

    # path for add a review view

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
