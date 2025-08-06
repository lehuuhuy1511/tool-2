from sheet_handler import read_sheet_data
from mail_reader import read_email_content
from form_filler import fill_form

def process_sheet():
    data = read_sheet_data()
    print("📄 Dữ liệu Google Sheet:")
    for row in data:
        print(row)

    url = read_email_content()
    fill_form(url)

    # Ví dụ: ghi lại kết quả xử lý
    append_to_sheet([["Đã xử lý email với URL", url]])

if __name__ == "__main__":
    subject, body = read_email_content("youremail@gmail.com", "your_app_password")
    print("📩 Subject:", subject)
    print("📩 Body:", body)

