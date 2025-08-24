from django.shortcuts import redirect, render, get_object_or_404
from .models import Song
import json

def home_view(request):
    songs = Song.objects.all()
    return render(request, "index.html", {"songs": songs})

# ---------------- Player View ----------------
def player_view(request, song_id):
    songs = list(Song.objects.all())
    current_song = get_object_or_404(Song, id=song_id)

    playlist = [
        {
            "id": s.id,
            "title": s.title,
            "artist": s.artist,
            "image": s.cover_image.url if s.cover_image else "/media/covers/default.jpg",   # ✅ FIXED here
            "audio": s.audio_file.url if s.audio_file else "",
        }
        for s in songs
    ]

    current_index = next(i for i, s in enumerate(songs) if s.id == current_song.id)

    return render(
    request,
    "main.html",
    {
        "song": current_song,
        "playlist_json": json.dumps(playlist),
        "current_index": current_index,
    },
)


# ---------------- Favorites (Session Based) ----------------
def favorites_view(request):
    favorite_ids = request.session.get("favorites", [])
    favorites = Song.objects.filter(id__in=favorite_ids)
    return render(request, "favorites.html", {"favorites": favorites})

def add_to_favorites(request, song_id):
    favorites = request.session.get("favorites", [])
    if song_id not in favorites:
        favorites.append(song_id)
    request.session["favorites"] = favorites
    return redirect("favorites")

def remove_from_favorites(request, song_id):
    favorites = request.session.get("favorites", [])
    if song_id in favorites:
        favorites.remove(song_id)
    request.session["favorites"] = favorites
    return redirect("favorites")
