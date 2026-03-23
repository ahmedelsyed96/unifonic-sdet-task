import os
import openpyxl

# this data class is created only for framework design and not used in this Test
class HomePageData:

    @staticmethod
    def getTestData(test_case_name):
        Dict = {}

        file_path = os.path.join(os.path.dirname(__file__), "PythonDemo.xlsx")

        book = openpyxl.load_workbook(file_path)
        sheet = book.active

        for i in range(1, sheet.max_row + 1):
            if sheet.cell(row=i, column=1).value == test_case_name:
                for j in range(2, sheet.max_column + 1):
                    Dict[sheet.cell(row=1, column=j).value] = sheet.cell(row=i, column=j).value

                return [Dict]

        return [{}]