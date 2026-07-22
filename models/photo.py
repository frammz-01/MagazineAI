from dataclasses import dataclass


@dataclass
class Photo:

    path: str

    filename: str

    car: str = ""

    magazine: str = ""

    year: str = ""

    description: str = ""

    status: str = "Не обработано"

    published: bool = False