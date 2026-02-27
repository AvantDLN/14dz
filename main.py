# phone.py

from typing import Any

class Phone:
    def __init__(
        self, 
        brand: str, 
        model: str, 
        price: float, 
        color: str, 
        storage_gb: int, 
        is_in_stock: bool
    ) -> None:
        self.brand: str = brand
        self.model: str = model
        self.price: float = price
        self.color: str = color
        self.storage_gb: int = storage_gb
        self.is_in_stock: bool = is_in_stock

    def get_full_name(self) -> str:
        """Возвращает полное название телефона: 'Бренд Модель'"""
        return f"{self.brand} {self.model}"

    def apply_discount(self, discount_percent: float) -> None:
        """Применяет скидку к цене телефона"""
        if discount_percent < 0 or discount_percent > 100:
            raise ValueError("Процент скидки должен быть между 0 и 100")
        self.price -= self.price * discount_percent / 100

    def check_availability(self) -> str:
        """Проверяет наличие телефона"""
        return "В наличии" if self.is_in_stock else "Нет в наличии"

    def __str__(self) -> str:
        return (
            f"{self.get_full_name()} | Цвет: {self.color} | "
            f"Память: {self.storage_gb}GB | Цена: {self.price:.2f} ₽ | "
            f"{self.check_availability()}"
        )

# --- Демонстрация работы ---

if __name__ == "__main__":
    phone1 = Phone("Apple", "iPhone 14", 99990, "Black", 128, True)
    phone2 = Phone("Samsung", "Galaxy S23", 84990, "Silver", 256, True)
    phone3 = Phone("Xiaomi", "Redmi Note 12", 19990, "Blue", 128, False)
    phone4 = Phone("Google", "Pixel 7", 69990, "White", 128, True)

    phones = [phone1, phone2, phone3, phone4]

    for phone in phones:
        print(phone)
        print("Полное название:", phone.get_full_name())
        phone.apply_discount(10)  # применяем скидку 10%
        print("После скидки:", phone.price)
        print("Наличие:", phone.check_availability())
        print("-" * 50)