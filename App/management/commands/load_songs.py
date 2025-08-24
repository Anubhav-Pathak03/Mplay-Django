from django.core.management.base import BaseCommand
from App.models import Song
from mutagen.mp3 import MP3
from mutagen.id3 import ID3, APIC, TIT2, TPE1
from django.core.files.base import ContentFile
import os
from django.conf import settings
from pathlib import Path

DEFAULT_COVER = "covers/default.jpg"  # media/covers/default.jpg pehle bana lo

class Command(BaseCommand):
    help = "Load songs from media/songs folder"

    def handle(self, *args, **kwargs):
        songs_folder = Path(settings.MEDIA_ROOT) / "songs"

        for filename in os.listdir(songs_folder):
            if filename.endswith(".mp3"):
                file_path = songs_folder / filename
                title = filename.replace(".mp3", "")
                artist = "Unknown"
                cover_image = None

                try:
                    tags = ID3(file_path)
                    if TIT2 in tags:
                        title = str(tags[TIT2])
                    if TPE1 in tags:
                        artist = str(tags[TPE1])

                    # Album art extract
                    for tag in tags.values():
                        if isinstance(tag, APIC):
                            cover_image = ContentFile(tag.data, name=f"{title}.jpg")
                            break
                except:
                    pass

                song, created = Song.objects.get_or_create(
                    title=title,
                    defaults={
                        "artist": artist,
                        "audio_file": f"songs/{filename}"
                    }
                )

                if cover_image:
                    song.cover_image.save(f"{title}.jpg", cover_image, save=True)
                elif not song.cover_image:
                    song.cover_image.name = DEFAULT_COVER
                    song.save()

        self.stdout.write(self.style.SUCCESS("Songs loaded successfully!"))
