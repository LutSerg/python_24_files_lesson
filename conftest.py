import os
import zipfile

import pytest

resource_dir = 'resources'

ZIP_PATH = os.path.join(resource_dir, 'test_zip_file.zip')
pdf_path = os.path.join(resource_dir, 'test_pdf_file.pdf')
csv_path = os.path.join(resource_dir, 'test_csv.csv')
xlsx_path = os.path.join(resource_dir, 'test_excel.xlsx')


@pytest.fixture(scope='session', autouse=True)
def create_zip_file():
    with zipfile.ZipFile(ZIP_PATH, 'w') as zf:
        for file in (pdf_path, csv_path, xlsx_path):
            zf.write(file)

    yield

    if os.path.exists(ZIP_PATH):
        os.remove(ZIP_PATH)
