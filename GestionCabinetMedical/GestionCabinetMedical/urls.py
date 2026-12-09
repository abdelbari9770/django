from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('AccountApp.urls')),
    path('rdv/', include('AppointmentApp.urls')),
]

# Servir les fichiers uploadés (ordonnances) en développement
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
