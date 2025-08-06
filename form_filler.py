from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
import time
import random

# Danh sách tỉnh, thành phố và địa chỉ mẫu
prefectures = [
    "北海道", "青森県", "岩手県", "宮城県", "秋田県", "山形県", "福島県",
    "茨城県", "栃木県", "群馬県", "埼玉県", "千葉県", "東京都", "神奈川県",
    "新潟県", "富山県", "石川県", "福井県", "山梨県", "長野県",
    "岐阜県", "静岡県", "愛知県", "三重県",
    "滋賀県", "京都府", "大阪府", "兵庫県", "奈良県", "和歌山県",
    "鳥取県", "島根県", "岡山県", "広島県", "山口県",
    "徳島県", "香川県", "愛媛県", "高知県",
    "福岡県", "佐賀県", "長崎県", "熊本県", "大分県", "宮崎県", "鹿児島県", "沖縄県"
]
cities = ["新宿区", "渋谷区", "港区", "中央区", "千代田区"]
streets = ["1丁目2-3", "2丁目3-4", "3丁目4-5", "4丁目5-6", "5丁目6-7"]

# Hàm random địa chỉ, điện thoại
def random_japanese_postcode():
    return f"{random.randint(1000000, 9999999):07d}"

def random_japanese_phone():
    head = random.choice(["090", "080", "070"])
    middle = random.randint(1000, 9999)
    end = random.randint(1000, 9999)
    return f"{head}{middle:04d}{end:04d}"

def random_japanese_address():
    return {
        "postcode": random_japanese_postcode(),
        "prefecture": random.choice(prefectures),
        "city": random.choice(cities),
        "street": random.choice(streets),
        "building": "ポケモンタワー101号室"
    }

# Hàm tự động điền form
def auto_fill_pokemon_form(url="https://www.pokemoncenter-online.com/new-customer/?token=7flNwoHIA0waxo6g6YuSeWAH8hacjaXuiSNQ0wv%2BzbQ%3D"):
    options = Options()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--start-maximized")  # phóng to trình duyệt
    driver = webdriver.Chrome(options=options)

    print("🌐 Đang truy cập:", url)
    driver.get(url)
    time.sleep(3)

    address = random_japanese_address()
    phone = random_japanese_phone()
    password = "StrongPass123@"

    try:
        # Biệt danh, tên, furigana
        driver.find_element(By.CSS_SELECTOR, "#registration-form-nname").send_keys("たろう")
        driver.find_element(By.CSS_SELECTOR, "#registration-form-fname").send_keys("たろう")
        driver.find_element(By.CSS_SELECTOR, "#registration-form-kana").send_keys("タロウ")

        # Ngày sinh
        driver.find_element(By.CSS_SELECTOR, "#registration-form-birthdayyear").send_keys("1990")
        driver.find_element(By.CSS_SELECTOR, "#registration-form-birthdaymonth").send_keys("08")
        driver.find_element(By.CSS_SELECTOR, "#registration-form-birthdayday").send_keys("02")

        # Giới tính
        driver.find_element(By.NAME, "dwfrm_profile_customer_gender").send_keys("1")

        # Địa chỉ
        driver.find_element(By.ID, "registration-form-postcode").send_keys("1500001")
        driver.find_element(By.CSS_SELECTOR, "#registration-form-address-level2").send_keys(address["city"])

        # ✅ Điền 番地 (số nhà) và gửi sự kiện change
        address_line1 = driver.find_element(By.ID, "registration-form-address-line1")
        address_line1.click()
        address_line1.clear()
        address_line1.send_keys(address["street"])  # ví dụ: 2丁目3-4
        address_line1.send_keys(Keys.TAB)
        driver.execute_script("arguments[0].dispatchEvent(new Event('change'))", address_line1)

        # Tòa nhà
        driver.find_element(By.CSS_SELECTOR, "#registration-form-address-line2").send_keys(address["building"])

        # Số điện thoại
        driver.find_element(By.CSS_SELECTOR, "#register-form > dl:nth-child(7) > dd:nth-child(14) > input").send_keys(phone)

        # Mật khẩu
        driver.find_element(By.CSS_SELECTOR, "#register-form > dl:nth-child(7) > dd:nth-child(18) > div > input").send_keys(password)
        driver.find_element(By.CSS_SELECTOR, "#register-form > dl:nth-child(7) > dd:nth-child(20) > div > input").send_keys(password)

        # Checkbox
        driver.find_element(By.CSS_SELECTOR, "#terms").click()
        driver.find_element(By.CSS_SELECTOR, "#privacyPolicy").click()

        print("✅ Đã điền xong form.")
    except Exception as e:
        print("❌ Lỗi khi điền form:", e)

    print("⏳ Trình duyệt vẫn đang mở... Nhấn Ctrl+C để dừng thủ công.")
    while True:
        time.sleep(1)

if __name__ == "__main__":
    auto_fill_pokemon_form()
