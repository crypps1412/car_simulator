# Car simulator

## Yêu cầu cài đặt
- [Python 3.7+](https://www.python.org/downloads/)

## Chuyển đổi CKas csv thành CKas mcode
- Chạy file `convert_csv_to_mcode.py` lần đầu để tạo ra 2 folder `private/base_csv` và `private/base_mcode`
```sh
python convert_csv_to_mcode.py
```

- Copy file csv chứa data chuyển động của bệ CKas vào folder `private/base_csv`

- Chạy file`convert_csv_to_mcode.py` lần 2 để chuyển đổi toàn bộ file csv được copy thành file mcode (cùng tên) trong folder `private/base_mcode`
```sh
python convert_csv_to_mcode.py
```

**Lưu ý:**
```
- Chương trình mặc định coi hàng 1 của file csv là header, và bỏ qua hàng này.
- Data mỗi hàng trong file csv mặc định là (timestamp, x, y, z, roll, pitch, yaw)
```