from django.urls import path, include
from . import views
from django.conf import settings
from django.conf.urls.static import static 

urlpatterns = [
    path('', views.blueprints, name="blueprintss"),
    path('home', views.home, name="home"),
    path('blueprints', views.blueprints, name="blueprints"),
    path('blueprints/blueprint', views.blueprint, name="blueprint"),
    path('planetsandworlds/', views.planetsandworlds, name="planetsandworlds"),
    path('planetsandworlds/planetandworld', views.planetandworld, name="planetandworld"),
    path('signup', views.signup, name="signup"),
    path('login', views.login, name="login"),
    path('uploads', views.uploads, name="uploads"),
    path('blueprints/search', views.search, name="search"),
    path('planetsandworlds/search', views.search, name="pla_search"),
    path('blueprints/category', views.category, name="category"),
    path('planetsandworlds/uploads', views.pla_uploads, name="pla_uploads"),
    path('download', views.download, name="download"),
    path('blueprints/uploads', views.blue_uploads, name="blue_uploads"),
    path('logout', views.logout, name="logout"),
    path('download/<str:filename>', views.download_file, name="download_file")
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)