import pandas as pd
path = "/Users/tanusaini/Python_/python_2/sample pdf/Annual Calendar.xlsx"
df = pd.read_excel(path)
# print(df)
# print(dir(pd))

sheets = pd.read_excel(path , sheet_name=None)
# display all sheet names
print(sheets.keys())