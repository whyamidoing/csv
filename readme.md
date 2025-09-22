
Установка:

    git clone https://github.com/whyamidoing/csv.git
    cd csv

Установка зависимостей

    pip install -r requirements.txt

Примеры использования(запуск происходит из папки src)

    python main.py --files students.csv --report student-performance
    
    python main.py --files students1.csv students2.csv --report student-performance

Для добавления нового отчета, необходимо создать новый класс наследуемый от Report,
после чего добавить его в allowed_reports (main.py).