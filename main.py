
import sys
import csv

from PySide6.QtWidgets import (
    QApplication,
    QDialog,
    QFileDialog,
    QMessageBox,
    QTableWidgetItem,
    QHeaderView,
    QAbstractItemView
)

from PySide6.QtCore import Qt

from jkh import  Ui_dialogMain

from csv_service import read_requests_csv

from duplicate_detector import find_duplicates

class MainDialog(QDialog):

    def __init__(self):

        super().__init__()

        # Загружаем интерфейс из Qt Designer.

        self.ui = Ui_dialogMain()

        self.ui.setupUi(self)

        # Здесь будем хранить исходные обращения.

        self.requests = []

        # Здесь будем хранить результаты поиска.

        self.duplicate_rows = []

        # Определяем, что сейчас отображается в таблице.

        self.current_view = "source"

        # Подключаем кнопку загрузки.

        self.ui.btnLoadCsv.clicked.connect(
            self.load_csv
        )

        # Подключаем кнопку проверки.

        self.ui.btnCheck.clicked.connect(
            self.toggle_view
        )

        # Подключаем кнопку экспорта.

        self.ui.btnExport.clicked.connect(
            self.export_results
        )

        # Заполняем выпадающий список.

        self.ui.comboMode.clear()

        self.ui.comboMode.addItems([
            "Все повторы",
            "По гражданину",
            "По адресу"
        ])

        # Подключаем изменение режима проверки.

        self.ui.comboMode.currentIndexChanged.connect(
            self.on_mode_changed
        )

        # Первоначальное состояние кнопок.

        self.ui.btnCheck.setEnabled(False)

        self.ui.btnExport.setEnabled(False)

        self.ui.labelStatus.setText(
            "Файл не загружен"
        )

    def fill_table(self, rows, columns):

        table = self.ui.tableRequests

        # Отключаем сортировку на время заполнения.

        table.setSortingEnabled(False)

        # Очищаем прежнее содержимое.

        table.clearContents()

        # Устанавливаем количество столбцов.

        table.setColumnCount(len(columns))

        # Устанавливаем количество строк.

        table.setRowCount(len(rows))

        # Устанавливаем заголовки.

        table.setHorizontalHeaderLabels([
            title for title, key in columns
        ])

        # Запрещаем редактирование ячеек.

        table.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        # Выбираем целые строки.

        table.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        table.setAlternatingRowColors(True)

        # Заполняем таблицу.

        for row_index, row in enumerate(rows):

            for col_index, (title, key) in enumerate(columns):

                value = str(row.get(key, ""))

                item = QTableWidgetItem(value)

                item.setFlags(
                    item.flags()
                    & ~Qt.ItemFlag.ItemIsEditable
                )

                table.setItem(
                    row_index,
                    col_index,
                    item
                )

        # Настраиваем ширину столбцов.

        table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.ResizeToContents
        )

        table.horizontalHeader().setStretchLastSection(True)

        table.resizeRowsToContents()

        table.setSortingEnabled(True)


    def load_csv(self):

        # Открываем диалог выбора файла.

        path, _ = QFileDialog.getOpenFileName(
            self,
            "Выберите CSV-файл",
            "",
            "CSV Files (*.csv)"
        )

        # Если пользователь отменил выбор.

        if not path:
            return

        try:

            # Считываем данные из CSV.

            new_requests = read_requests_csv(path)

            if not new_requests:

                QMessageBox.warning(
                    self,
                    "Внимание",
                    "В файле нет обращений"
                )

                return

            self.requests = new_requests

            # Описываем столбцы исходной таблицы.

            source_columns = [

             ("ID заявки", "id"),
             ("ФИО", "fio"),
             ("Телефон", "phone"),
             ("Email", "email"),
             ("Адрес", "address"),
             ("Категория", "category"),
             ("Описание обращения", "problem"),
             ("Статус", "status"),
             ("Дата обращения", "created_at")

             ]

            # Заполняем таблицу.

            self.fill_table(
                self.requests,
                source_columns
            )

            # Сбрасываем предыдущие результаты.

            self.duplicate_rows = []

            self.current_view = "source"

            # Меняем заголовок рабочей области.

            self.ui.groupBoxSource.setTitle(
                "Исходные обращения граждан"
            )

            self.ui.btnCheck.setText("Проверить")

            self.ui.btnCheck.setEnabled(True)

            self.ui.btnExport.setEnabled(False)

            # Обновляем строку состояния.

            self.ui.labelStatus.setText(
                f"Загружено обращений: {len(self.requests)}"
            )

        except Exception as error:

            QMessageBox.critical(
                self,
                "Ошибка загрузки",
                str(error)
            )

    def check_duplicates(self, show_message=True):

        if not self.requests:
            return

        # Получаем режим проверки.

        mode = self.ui.comboMode.currentText()

        # Передаём данные алгоритму.

        self.duplicate_rows = find_duplicates(
            self.requests,
            mode
        )

        # Формируем заголовки результатов.

        result_columns = [

            ("Тип совпадения", "match_type"),
            ("Группа", "group_id"),
            ("ФИО", "fio"),
            ("Контакты", "contact"),
            ("ID заявки", "id"),
            ("Адрес", "address"),
            ("Категория", "category"),
            ("Проблема", "problem"),
            ("Статус", "status"),
            ("Дата обращения", "created_at"),
            ("Количество заявок", "group_count")

        ]

        # Перезаполняем ту же таблицу.

        self.fill_table(
            self.duplicate_rows,
            result_columns
        )

        # Изменяем название рабочей области.

        self.ui.groupBoxSource.setTitle(
            "Результаты обнаружения повторных обращений"
        )

        self.current_view = "results"

        self.ui.btnCheck.setText(
            "Показать исходные"
        )

        self.ui.btnExport.setEnabled(
            bool(self.duplicate_rows)
        )

        # Подсчитываем группы.

        groups = len(set(
            (
                row["match_type"],
                row["group_id"]
            )
            for row in self.duplicate_rows
        ))

        self.ui.labelStatus.setText(
            f"Проверка завершена. "
            f"Найдено групп: {groups}. "
            f"Строк результатов: {len(self.duplicate_rows)}"
        )

        if not self.duplicate_rows and show_message:

            QMessageBox.information(
                self,
                "Результат проверки",
                "Повторных обращений не обнаружено"
            )

    def show_source(self):

        source_columns = [

            ("ID заявки", "id"),
            ("ФИО", "fio"),
            ("Телефон", "phone"),
            ("Email", "email"),
            ("Адрес", "address"),
            ("Проблема", "problem"),
            ("Статус", "status"),
            ("Дата обращения", "created_at")

        ]

        self.fill_table(
            self.requests,
            source_columns
        )

        self.current_view = "source"

        self.ui.groupBoxSource.setTitle(
            "Исходные обращения граждан"
        )

        self.ui.btnCheck.setText("Проверить")

        self.ui.btnExport.setEnabled(False)

        self.ui.labelStatus.setText(
            f"Исходные данные. "
            f"Всего обращений: {len(self.requests)}"
        )


    def toggle_view(self):

        if self.current_view == "source":

            self.check_duplicates()

        else:

            self.show_source()


    def on_mode_changed(self, index):

        if self.current_view == "results":

            self.check_duplicates(show_message=False)

    def export_results(self):

        if not self.duplicate_rows:
            return

        path, _ = QFileDialog.getSaveFileName(
            self,
            "Сохранить результаты",
            "duplicates.csv",
            "CSV Files (*.csv)"
        )

        if not path:
            return

        if not path.lower().endswith(".csv"):
            path += ".csv"

        columns = [

            ("Тип совпадения", "match_type"),
            ("Группа", "group_id"),
            ("ФИО", "fio"),
            ("Контакты", "contact"),
            ("ID заявки", "id"),
            ("Адрес", "address"),
            ("Категория", "category"),
            ("Проблема", "problem"),
            ("Статус", "status"),
            ("Дата обращения", "created_at"),
            ("Количество заявок", "group_count")

        ]

        try:

            with open(
                path,
                "w",
                encoding="utf-8-sig",
                newline=""
            ) as file:

                writer = csv.writer(
                    file,
                    delimiter=";"
                )

                # Записываем названия столбцов.

                writer.writerow([
                    title for title, key in columns
                ])

                # Записываем результаты.

                for row in self.duplicate_rows:

                    writer.writerow([
                        row.get(key, "")
                        for title, key in columns
                    ])

            QMessageBox.information(
                self,
                "Экспорт",
                "Результаты успешно сохранены!"
            )

        except Exception as error:

            QMessageBox.critical(
                self,
                "Ошибка экспорта",
                str(error)
            )

if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = MainDialog()

    window.show()

    sys.exit(app.exec())
