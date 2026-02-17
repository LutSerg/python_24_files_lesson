from io import BytesIO
from zipfile import ZipFile

from PyPDF2 import PdfReader
from openpyxl import load_workbook

from conftest import ZIP_PATH


def test_files_in_archive():
    with ZipFile(ZIP_PATH) as zf:
        print(zf.namelist())

    assert 'resources/test_csv.csv' in zf.namelist()
    assert 'resources/test_excel.xlsx' in zf.namelist()
    assert 'resources/test_pdf_file.pdf' in zf.namelist()


def test_scv_files_in_archive(create_zip_file):
    with ZipFile(ZIP_PATH) as zf:
        with zf.open('resources/test_csv.csv') as csv_file:
            csv_file_content = csv_file.read().decode("utf-8")

    assert "Files lesson" in csv_file_content


def test_pdf_files_in_archive(create_zip_file):
    with ZipFile(ZIP_PATH) as zf:
        with zf.open('resources/test_pdf_file.pdf') as pdf_file:
            pdf_content = PdfReader(BytesIO(pdf_file.read()))

            number_of_pages = len(pdf_content.pages)
            print(number_of_pages)

    assert number_of_pages == 1

    page_content = pdf_content.pages[0]
    text = page_content.extract_text()
    print(text)

    assert 'этотестовый файл для урока пофайлам' in text


def test_xlsx_files_in_archive(create_zip_file):
    with ZipFile(ZIP_PATH) as zf:
        with zf.open('resources/test_excel.xlsx') as xlsx_file:
            wb = load_workbook(filename=xlsx_file, read_only=True)
            sheet = wb.active
            rows = [list(row) for row in sheet.iter_rows(values_only=True)]

    assert ['Имя', 'Фамилия', 'Возраст', 'Хобби'] in rows
    assert ['Катя', 'Миронова', 35, 'Музыка'] in rows
    assert ['Вадим', 'Роднов', 27, 'Выжигание'] in rows
    assert ['Ирина', 'Аллегрова', 60, 'Пение'] in rows
