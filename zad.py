class SpaceSection:
    def __init__(self, name, oxygen_level, temperature, access_code, pressure=1013):
        self.name = name
        self.__oxygen_level = oxygen_level
        self.__temperature = temperature
        self.__access_code = str(access_code)
        self.__pressure = pressure  # новое приватное поле (давление в мбар)
        self.__captain_password = "admin123"  # пароль капитана

    # Геттеры
    def get_oxygen(self):
        return f"Уровень кислорода в {self.name}: {self.__oxygen_level}%"

    def get_temperature(self):
        return f"Температура в {self.name}: {self.__temperature}°C"

    def get_pressure(self):
        return f"Давление в {self.name}: {self.__pressure} мбар"

    def get_access_code(self, password):
        if password == self.__captain_password:
            return f"Код доступа к {self.name}: {self.__access_code}"
        else:
            return "Доступ запрещен! Неверный пароль капитана!"

    # Сеттеры
    def set_oxygen(self, level):
        if 0 <= level <= 100:
            self.__oxygen_level = level
            print(f"Уровень кислорода в {self.name} изменен на {level}%")
        else:
            print("Ошибка! Уровень кислорода должен быть от 0 до 100")

    def set_temperature(self, temp):
        if -50 <= temp <= 50:
            self.__temperature = temp
            print(f"Температура в {self.name} изменена на {temp}°C")
        else:
            print("Ошибка! Температура должна быть от -50 до +50")

    def set_pressure(self, pressure):
        if 800 <= pressure <= 1100:
            self.__pressure = pressure
            print(f"Давление в {self.name} изменено на {pressure} мбар")
        else:
            print("Ошибка! Давление должно быть от 800 до 1100 мбар")

    def set_access_code(self, old_code, new_code):
        if old_code == self.__access_code:
            if len(str(new_code)) == 4 and str(new_code).isdigit():
                self.__access_code = str(new_code)
                print(f"Код доступа к {self.name} успешно изменен")
            else:
                print("Новый код должен состоять из 4 цифр!")
        else:
            print("Неверный текущий код доступа!")

    def emergency_report(self, password):
        if password == self.__captain_password:
            print("\n" + "=" * 40)
            print(f"АВАРИЙНЫЙ ОТЧЕТ: {self.name}")
            print(f"Кислород: {self.__oxygen_level}%")
            print(f"Температура: {self.__temperature}°C")
            print(f"Давление: {self.__pressure} мбар")
            print(f"Код доступа: {self.__access_code}")
            print("=" * 40)
        else:
            print("Только капитан может просматривать аварийные отчеты!")


# Диалоговая система взаимодействия
def main():
    print("ЗАПУСК СИСТЕМЫ КОСМИЧЕСКОГО КОРАБЛЯ")
    print("=" * 50)

    # Создаем отсек
    section = SpaceSection("Командный отсек", 80, 21, "4321", 1013)

    while True:
        print("\n--- МЕНЮ УПРАВЛЕНИЯ ОТСЕКОМ ---")
        print("1. Показать уровень кислорода")
        print("2. Показать температуру")
        print("3. Показать давление")
        print("4. Показать код доступа (требуется пароль капитана)")
        print("5. Изменить уровень кислорода")
        print("6. Изменить температуру")
        print("7. Изменить давление")
        print("8. Сменить код доступа")
        print("9. Аварийный отчет (требуется пароль капитана)")
        print("0. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            print(section.get_oxygen())
        elif choice == "2":
            print(section.get_temperature())
        elif choice == "3":
            print(section.get_pressure())
        elif choice == "4":
            password = input("Введите пароль капитана: ")
            print(section.get_access_code(password))
        elif choice == "5":
            try:
                level = int(input("Введите уровень кислорода (0-100): "))
                section.set_oxygen(level)
            except ValueError:
                print("Ошибка! Введите число.")
        elif choice == "6":
            try:
                temp = int(input("Введите температуру (-50 до +50): "))
                section.set_temperature(temp)
            except ValueError:
                print("Ошибка! Введите число.")
        elif choice == "7":
            try:
                pressure = int(input("Введите давление (800-1100 мбар): "))
                section.set_pressure(pressure)
            except ValueError:
                print("Ошибка! Введите число.")
        elif choice == "8":
            old = input("Введите текущий код доступа: ")
            new = input("Введите новый код (4 цифры): ")
            section.set_access_code(old, new)
        elif choice == "9":
            password = input("Введите пароль капитана: ")
            section.emergency_report(password)
        elif choice == "0":
            print("Завершение работы системы.")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

        if __name__ == "__main__":
            main()