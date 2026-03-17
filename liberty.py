import os
import pickle

class LibraryEntity:
    def __init__(self, name):
        self._name = name
    
    def get_name(self):
        return self._name
    
    def set_name(self, name):
        self._name = name

class Book(LibraryEntity):
    def __init__(self, title, author, status="доступна"):
        super().__init__(title)
        self._author = author
        self._status = status
    
    def get_author(self):
        return self._author
    
    def get_status(self):
        return self._status
    
    def set_status(self, status):
        self._status = status
    
    def __str__(self):
        return f"{self._name} - {self._author} - {self._status}"

class User(LibraryEntity):
    def __init__(self, name):
        super().__init__(name)
        self._borrowed_books = []
    
    def borrow_book(self, book):
        if book.get_status() == "доступна":
            self._borrowed_books.append(book)
            book.set_status("выдана")
            return True
        return False
    
    def return_book(self, book_title):
        for book in self._borrowed_books:
            if book.get_name() == book_title:
                self._borrowed_books.remove(book)
                book.set_status("доступна")
                return True
        return False
    
    def get_borrowed_books(self):
        return self._borrowed_books.copy()
    
    def __str__(self):
        return f"Пользователь: {self._name}"

class Librarian(User):
    def __init__(self, name):
        super().__init__(name)
    
    def add_book(self, library, title, author):
        new_book = Book(title, author)
        library.add_book(new_book)
        return f"Книга '{title}' добавлена"
    
    def remove_book(self, library, title):
        return library.remove_book(title)
    
    def register_user(self, library, name):
        new_user = User(name)
        library.add_user(new_user)
        return f"Пользователь '{name}' зарегистрирован"
    
    def view_all_users(self, library):
        return library.get_all_users()
    
    def view_all_books(self, library):
        return library.get_all_books()

class Library:
    def __init__(self):
        self._books = []
        self._users = []
        self._librarian = Librarian("Главный библиотекарь")
        self._data_file = "library_data.pkl"
        self._load_data()
    
    def add_book(self, book):
        self._books.append(book)
        self._save_data()
    
    def remove_book(self, title):
        for book in self._books:
            if book.get_name() == title:
                self._books.remove(book)
                self._save_data()
                return f"Книга '{title}' удалена"
        return f"Книга '{title}' не найдена"
    
    def add_user(self, user):
        self._users.append(user)
        self._save_data()
    
    def get_all_users(self):
        return self._users.copy()
    
    def get_all_books(self):
        return self._books.copy()
    
    def find_user(self, name):
        for user in self._users:
            if user.get_name() == name:
                return user
        return None
    
    def find_book(self, title):
        for book in self._books:
            if book.get_name() == title:
                return book
        return None
    
    def get_available_books(self):
        available = []
        for book in self._books:
            if book.get_status() == "доступна":
                available.append(book)
        return available
    
    def _save_data(self):
        with open(self._data_file, 'wb') as f:
            data = {
                'books': self._books,
                'users': self._users,
                'librarian': self._librarian
            }
            pickle.dump(data, f)
    
    def _load_data(self):
        if os.path.exists(self._data_file):
            with open(self._data_file, 'rb') as f:
                data = pickle.load(f)
                self._books = data.get('books', [])
                self._users = data.get('users', [])
                self._librarian = data.get('librarian', Librarian("Главный библиотекарь"))

def librarian_menu(library, librarian):
    while True:
        print("\nМЕНЮ БИБЛИОТЕКАРЯ")
        print("1. Добавить новую книгу")
        print("2. Удалить книгу")
        print("3. Зарегистрировать пользователя")
        print("4. Список всех пользователей")
        print("5. Список всех книг")
        print("6. Выйти")
        
        choice = input("Выберите действие: ")
        
        if choice == "1":
            title = input("Введите название книги: ")
            author = input("Введите автора книги: ")
            print(librarian.add_book(library, title, author))
        
        elif choice == "2":
            title = input("Введите название книги для удаления: ")
            print(librarian.remove_book(library, title))
        
        elif choice == "3":
            name = input("Введите имя пользователя: ")
            print(librarian.register_user(library, name))
        
        elif choice == "4":
            users = librarian.view_all_users(library)
            print("\nСписок пользователей:")
            for user in users:
                print(user)
        
        elif choice == "5":
            books = librarian.view_all_books(library)
            print("\nСписок всех книг:")
            for book in books:
                print(book)
        
        elif choice == "6":
            break
        
        else:
            print("Неверный выбор")

def user_menu(library):
    name = input("Введите ваше имя: ")
    user = library.find_user(name)
    
    if not user:
        print("Пользователь не найден")
        return
    
    while True:
        print(f"\nМЕНЮ ПОЛЬЗОВАТЕЛЯ ({name}) ")
        print("1. Просмотреть доступные книги")
        print("2. Взять книгу")
        print("3. Вернуть книгу")
        print("4. Мои книги")
        print("5. Выйти")
        
        choice = input("Выберите действие: ")
        
        if choice == "1":
            books = library.get_available_books()
            print("\nДоступные книги:")
            if books:
                for book in books:
                    print(book)
            else:
                print("Нет доступных книг")
        
        elif choice == "2":
            title = input("Введите название книги: ")
            book = library.find_book(title)
            if book:
                if user.borrow_book(book):
                    library._save_data()
                    print(f"Книга '{title}' выдана")
                else:
                    print(f"Книга '{title}' недоступна")
            else:
                print("Книга не найдена")
        
        elif choice == "3":
            title = input("Введите название книги для возврата: ")
            if user.return_book(title):
                library._save_data()
                print(f"Книга '{title}' возвращена")
            else:
                print("У вас нет такой книги")
        
        elif choice == "4":
            books = user.get_borrowed_books()
            print("\nВаши книги:")
            if books:
                for book in books:
                    print(book)
            else:
                print("У вас нет взятых книг")
        
        elif choice == "5":
            break
        
        else:
            print("Неверный выбор")

def main():
    library = Library()
    
    while True:
        print("\nБИБЛИОТЕЧНАЯ СИСТЕМА")
        print("1. Войти как библиотекарь")
        print("2. Войти как пользователь")
        print("3. Выйти")
        
        role = input("Выберите роль: ")
        
        if role == "1":
            librarian_menu(library, library._librarian)
        elif role == "2":
            user_menu(library)
        elif role == "3":
            print("До свидания!")
            break
        else:
            print("Неверный выбор")

if __name__ == "__main__":
    main()  