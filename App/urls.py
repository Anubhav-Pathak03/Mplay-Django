from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from App import views

urlpatterns = [
    path('', views.home_view, name="index"),  # Homepage (all songs list)
    path('player/<int:song_id>/', views.player_view, name="player"),  # Player page for each song
    path('favorites/', views.favorites_view, name="favorites"),  # Favorites list page
    path('add-to-favorites/<int:song_id>/', views.add_to_favorites, name="add_to_favorites"),  # Add song to favorites
    path('remove-from-favorites/<int:song_id>/', views.remove_from_favorites, name="remove_from_favorites"),  # Remove song from favorites
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
