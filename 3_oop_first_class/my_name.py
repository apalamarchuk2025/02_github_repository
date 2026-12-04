from pathlib import Path
from tempfile import TemporaryDirectory
from typing import ClassVar


DEFAULT_EMAIL_DOMAIN = "itcollege.lviv.ua"


class MyName:
    names: ClassVar[list[str]] = []
    total_names: ClassVar[int] = 0

    def __init__(
        self,
        name: str | None = None,
        email_domain: str = DEFAULT_EMAIL_DOMAIN,
    ) -> None:
        if name is None:
            name = self.anonymous_user()
        if not isinstance(name, str) or not name.isalpha():
            raise ValueError("Ім'я може містити лише літери!")

        self.name = name.capitalize()
        if self.name not in MyName.names:
            MyName.names.append(self.name)

        MyName.total_names += 1
        self.id = MyName.total_names
        self.email = self.create_email(email_domain)

    @staticmethod
    def anonymous_user() -> str:
        return "Anonymous"

    def say_hello(self, greeting: str = "Hello") -> None:
        print(f"{greeting}, {self.name}!")

    @property
    def letters_count(self) -> int:
        return len(self.name)

    def create_email(self, domain: str = DEFAULT_EMAIL_DOMAIN) -> str:
        self.email = f"{self.name.lower()}@{domain}"
        return self.email

    @property
    def full_name(self) -> str:
        return f"User #{self.id}: {self.name} ({self.email})"

    def save_to_file(self, filename: str | Path = "users.txt") -> None:
        with Path(filename).open("a", encoding="utf-8") as file:
            file.write(f"{self.full_name}\n")


def main() -> None:
    artem = MyName("artem")
    anonymous = MyName(None)

    print("Моє ім'я:", artem.name)
    artem.say_hello("Вітаю")
    print("Кількість літер:", artem.letters_count)
    print("Ім'я для None:", anonymous.name)

    try:
        MyName("Artem123")
    except ValueError as error:
        print(f"Перевірка введення: {type(error).__name__}: {error}")

    print("Email за замовчуванням:", artem.email)
    print("Email після зміни домену:", artem.create_email("example.com"))
    print("Повне ім'я:", artem.full_name)

    names_to_create = ["Artem", "Marta", "Artem"]
    previous_total = MyName.total_names
    users_by_name = {
        name: MyName(name)
        for name in names_to_create
    }

    print("names:", MyName.names)
    print("Кількість імен у names:", len(MyName.names))
    print("total_names:", MyName.total_names)
    print("Створено в comprehension:", MyName.total_names - previous_total)
    print("Кількість ключів у словнику:", len(users_by_name))

    with TemporaryDirectory() as temp_dir:
        output_path = Path(temp_dir) / "users.txt"
        artem.save_to_file(output_path)
        saved_record = output_path.read_text(encoding="utf-8").strip()
        print("Запис у файлі:", saved_record)


if __name__ == "__main__":
    main()
