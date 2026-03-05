class DynamicArray:
    def __init__(self, capacity=8):
        """Створення масиву із заданою початковою ємністю."""
        self.capacity = capacity
        self.size = 0
        self.items = [0.0] * self.capacity # Імітуємо масив дійсних чисел

    def _increase_array(self):
        """Збільшення фізичного розміру масиву вдвічі."""
        new_capacity = self.capacity * 2 if self.capacity > 0 else 4
        new_items = [0.0] * new_capacity
        for i in range(self.size):
            new_items[i] = self.items[i]
        self.items = new_items
        self.capacity = new_capacity

    # --- ОБОВ'ЯЗКОВІ МЕТОДИ ---

    def print_array(self):
        """Відображення (виведення) масиву."""
        if self.size == 0:
            return "Масив порожній"
        return " ".join(str(self.items[i]) for i in range(self.size))

    def insert(self, index, item):
        """Додавання елементів в довільне місце."""
        if index < 0 or index > self.size:
            raise IndexError("Індекс поза межами")
        if self.size == self.capacity:
            self._increase_array()

        # Зсув елементів праворуч
        for i in range(self.size - 1, index - 1, -1):
            self.items[i + 1] = self.items[i]

        self.items[index] = float(item)
        self.size += 1

    def push_back(self, item):
        """Допоміжний метод для додавання в кінець."""
        self.insert(self.size, item)

    def remove_by_index(self, index):
        """Видалення елементів з довільного місця."""
        if self.size == 0:
            raise Exception("Масив порожній")
        if index < 0 or index >= self.size:
            raise IndexError("Індекс поза межами")

        # Зсув елементів ліворуч
        for i in range(index, self.size - 1):
            self.items[i] = self.items[i + 1]

        self.size -= 1
        # Очищення фізичної комірки в кінці
        self.items[self.size] = 0.0

    def get(self, index):
        """Пошук елементів по індексу."""
        if index < 0 or index >= self.size:
            raise IndexError("Індекс поза межами")
        return self.items[index]

    def find(self, key):
        """Пошук елементів по ключу (значенню). Повертає індекс."""
        for i in range(self.size):
            if self.items[i] == key:
                return i
        return -1

    # --- МЕТОДИ ЗА ВАРІАНТОМ 5 ---

    def get_max_element(self):
        """1. Обчислити максимальний елемент масиву."""
        if self.size == 0:
            raise Exception("Масив порожній")

        max_val = self.items[0]
        for i in range(1, self.size):
            if self.items[i] > max_val:
                max_val = self.items[i]
        return max_val

    def sum_before_last_positive(self):
        """2. Обчислити суму елементів, що розташовані до останнього додатного елемента."""
        last_positive_index = -1
        # Шукаємо останній додатний елемент (йдемо з кінця)
        for i in range(self.size - 1, -1, -1):
            if self.items[i] > 0:
                last_positive_index = i
                break

        # Якщо додатних елементів немає, або він перший (індекс 0), сума = 0
        if last_positive_index <= 0:
            return 0.0

        total_sum = 0.0
        for i in range(last_positive_index):
            total_sum += self.items[i]

        return total_sum

    def remove_elements_in_abs_range(self, a, b):
        """
        3. Видалити з масиву всі елементи, модуль яких знаходиться в інтервалі [a,b].
        Елементи, що звільняться в кінці масиву заповнити нулями.
        """
        # Йдемо з кінця на початок, щоб видалення не збивало індекси наступних перевірок
        for i in range(self.size - 1, -1, -1):
            if a <= abs(self.items[i]) <= b:
                self.remove_by_index(i)

        # Вимога "заповнити нулями" вже автоматично виконується в методі remove_by_index,
        # де після зменшення size ми робимо: self.items[self.size] = 0.0


# --- ТЕСТУВАННЯ (Пункт 3 з методички) ---
if __name__ == "__main__":
    arr = DynamicArray(5)

    # Заповнюємо масив дійсними числами
    elements = [2.5, -4.1, 7.3, 1.0, -8.5, 3.2, -5.0]
    for el in elements:
        arr.push_back(el)

    print(f"Початковий масив: {arr.print_array()} - ASD_2_code.py:126")

    # 1. Максимальний елемент
    print(f"Максимальний елемент: {arr.get_max_element()} - ASD_2_code.py:129")

    # 2. Сума до останнього додатного (останній додатний тут 3.2 на індексі 5)
    # Сума має бути: 2.5 + (-4.1) + 7.3 + 1.0 + (-8.5) = -1.8
    print(f"Сума елементів до останнього додатного: {arr.sum_before_last_positive():.2f} - ASD_2_code.py:133")

    # 3. Видалення за модулем в інтервалі [4.0, 6.0]
    # Мають видалитися -4.1 та -5.0
    arr.remove_elements_in_abs_range(4.0, 6.0)
    print(f"Масив після видалення елементів з модулем в [4.0, 6.0]: {arr.print_array()} - ASD_2_code.py:138")

    # Демонстрація того, що фізичні комірки в кінці заповнені нулями
    print(f"Фізичний стан масиву (включаючи прихований простір): {arr.items} - ASD_2_code.py:141")