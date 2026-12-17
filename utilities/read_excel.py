import os
from openpyxl import load_workbook


class ExcelReader:

    @staticmethod
    def read_excel_data(file_path, sheet_name, row, column):

        workbook_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            file_path
        )
        workbook = load_workbook(workbook_path)
        sheet = workbook[sheet_name]

        data = sheet.cell(row=row, column=column).value

        workbook.close()

        return data
