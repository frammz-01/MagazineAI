from pathlib import Path

from models.photo import Photo

import config


class PhotoManager:

    def __init__(self):

        self.photos = []

    def add_photo(self, file_path):

        path = Path(file_path)

        if not path.exists():
            return False

        if path.suffix.lower() not in config.SUPPORTED_IMAGES:
            return False

        file_path = str(path)

        for photo in self.photos:

            if photo.path == file_path:

                return False

        self.photos.append(

            Photo(

                path=file_path,

                filename=path.name

            )

        )

        return True

    def remove(self, index):

        if index < 0:

            return

        if index >= len(self.photos):

            return

        self.photos.pop(index)

    def clear(self):

        self.photos.clear()

    def get(self, index):

        return self.photos[index]

    def count(self):

        return len(self.photos)