import openpyxl

def load_excel_template(file_path):
  workbook = openpyxl.load_workbook(file_path)

  sheet = workbook.active

  header = []

  for cell in sheet[1]:
    header.append(cell.value)

  expected_headers = [
        "Test Case ID",
        "Title",
        "Description",
        "Preconditions",
        "Test Steps",
        "Expected Result",
        "Priority"
    ]
  if header != expected_headers:
        raise ValueError("Invalid Excel template! Please upload the correct template.")
  
  return workbook ,sheet ,header



def add_test_cases(sheet, test_cases):

    sheet.delete_rows(2, sheet.max_row)

    for test_case in test_cases:

        row = [
            test_case.test_case_id,
            test_case.title,
            test_case.description,
            test_case.preconditions,
            "\n".join(test_case.test_steps),
            test_case.expected_result,
            test_case.priority
        ]

        sheet.append(row)