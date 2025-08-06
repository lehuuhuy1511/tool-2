import os
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

# ID của Google Sheet bạn muốn kết nối
SPREADSHEET_ID = "176Ir8tDM9hxRElojIDXwhOFyNSgvivQ27_KMFFVMeII"
RANGE_NAME = "Sheet1!A:D"  # Sheet1 và các cột từ A đến D

SCOPES = ["https://www.googleapis.com/auth/spreadsheets.readonly"]

def connect_to_google_sheets():
    creds = Credentials.from_service_account_file("credentials.json", scopes=SCOPES)
    service = build("sheets", "v4", credentials=creds)
    sheet = service.spreadsheets()
    return sheet

def read_sheet_data():
    sheet = connect_to_google_sheets()
    result = sheet.values().get(spreadsheetId=SPREADSHEET_ID, range=RANGE_NAME).execute()
    values = result.get("values", [])

    if not values:
        print("Không có dữ liệu nào trong Sheet.")
        return []
    else:
        print("📄 Dữ liệu Google Sheet:")
        for row in values:
            print(row)
        return values
def append_to_sheet(row_data):
    """
    Thêm một hàng mới vào cuối Google Sheet.
    row_data: List dữ liệu tương ứng với các cột (VD: ["email", "name", "status"])
    """
    creds = Credentials.from_service_account_file("credentials.json", scopes=SCOPES)
    service = build("sheets", "v4", credentials=creds)
    sheet = service.spreadsheets()

    request = sheet.values().append(
        spreadsheetId=SPREADSHEET_ID,
        range="Sheet1!A:D",
        valueInputOption="RAW",
        insertDataOption="INSERT_ROWS",
        body={"values": [row_data]},
    )
    response = request.execute()
    print("✅ Đã thêm vào sheet:", row_data)
