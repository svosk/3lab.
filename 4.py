from typing import List

class Product:
    category: str = "Товар"
    tax_rate: float = 0.20

    def __init__(self, title: str, price: float, publisher: str) -> None:
        self.title = title
        self.price = price
        self.publisher = publisher

    def __str__(self) -> str:
        return f"{self.title} (изд. {self.publisher}) - {self.price} руб."

    def apply_discount(self, percent: float) -> None:
        self.price *= (1 - percent / 100)

    def is_expensive(self, threshold: float = 5000) -> bool:
        return self.price > threshold


class PopularSong(Product):
    # атрибуты класса
    available_genres: List[str] = ["поп", "рок", "хип-хоп", "электроника"]
    media_formats: List[str] = ["MP3", "FLAC", "WAW"]

    def __init__(self, title: str, price: float, publisher: str,
                 artist: str, year: int, duration: float, genre: str) -> None:
        super().__init__(title, price, publisher)
        # дополнительные атрибуты объекта
        self.artist = artist
        self.year = year
        self.duration = duration  # длительность в минутах
        self.genre = genre
        self.popularity: int = 0  # рейтинг популярности

    def __str__(self) -> str:
        base = super().__str__()
        return f"{base} | Исполнитель: {self.artist}, {self.year} г., длит.: {self.duration} мин., жанр: {self.genre}"

    # проверить, является ли песня длинной
    def is_long(self, threshold: float = 4.0) -> bool:
        return self.duration > threshold

    # обновить популярность
    def update_popularity(self, new_value: int) -> None:
        self.popularity = new_value

    # проверить, подходит ли песня под указанный жанр
    def is_genre(self, genre_name: str) -> bool:
        return self.genre == genre_name


# создание объектов
song1 = PopularSong("Матушка", 399, "Gamma Music", "Татьяна Картукова", 2024, 2.52, "поп")
song2 = PopularSong("Пыяла", 249, "SILK", "АИГЕЛ", 2020, 3.30, "электроника")
song3 = PopularSong("Мне наплевать", 179, "VK Records", "Тимати", 2014, 4.05, "хип-хоп")

print(song1)
print(song2)
print(song3)

print(f"\n{song1.title} дорогая? {song1.is_expensive(200)}")
song2.apply_discount(10)
print(f"После скидки 10%: {song2}")

print(f"Песня '{song2.title}' длинная? {song2.is_long()}")

song1.update_popularity(95)
print(f"Популярность '{song1.title}' теперь: {song1.popularity}")

if song3.is_genre("хип-хоп"):
    print(f"'{song3.title}' действительно хип-хоп!")
