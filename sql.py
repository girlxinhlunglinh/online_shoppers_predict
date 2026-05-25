import pandas as pd
from urllib.parse import quote_plus
from sqlalchemy import create_engine

print("--- ĐANG TỰ ĐỘNG NẠP FILE CSV VÀO SQL SERVER THẬT ---")

# 1. Đọc file CSV bằng Pandas
df_to_upload = pd.read_csv('online_shoppers_intention.csv')

# 2. Điền thông tin SQL Server của bạn vào đây
server = 'DESKTOP-101K5JA'  # Thay bằng Server Name của bạn
database = 'Online_Shoppers'           # Thay bằng Tên Database của bạn
username = 'sa'                    # Thay bằng Username
password = '123'       # Thay bằng Password

# 3. Tạo đường dây kết nối chuẩn cho SQLAlchemy
driver = "ODBC Driver 17 for SQL Server"
params = quote_plus(f"DRIVER={driver};SERVER={server};DATABASE={database};UID={username};PWD={password}")
engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}")

# 4. Đẩy toàn bộ dữ liệu từ DataFrame vào SQL Server thật
# Tên bảng sẽ được lưu là 'online_shoppers_table'
df_to_upload.to_sql('online_shoppers_table', con=engine, index=False, if_exists='replace')

print("🎉 ĐÃ NẠP FILE CSV VÀO SQL SERVER THÀNH CÔNG RỒI BẠN ƠI!")