# **Phân tích và thiết kế: lộ trình Ahamove**

## **1. Input / Output**

| Chức năng          | Dữ liệu nhập       | Kết quả                           | Thông báo lỗi               |
| -------------------- | --------------------- | ----------------------------------- | ------------------------------ |
| 1. Xem lộ trình   | Danh sách điểm     | In danh sách                       | Chưa có điểm dừng nào.   |
| 2. Chèn điểm     | Vị trí, tên điểm | Chèn điểm, báo số điểm dịch | Vị trí sai, tên trống      |
| 3. Xóa điểm      | Vị trí              | Xóa điểm, báo số điểm dịch  | Lộ trình rỗng, vị trí sai |
| 4. Đảo lộ trình | Danh sách điểm     | Đảo thứ tự                      | Menu phụ sai                  |
| 5. Xoay lộ trình  | Vị trí k            | Đưa điểm k lên đầu           | Vị trí sai                   |
| Thoát               | Lựa chọn            | Kết thúc                          | Menu chính sai                |

## **2. Luồng chương trình**

1.Tạo lộ trình bằng `make_route()`.

2.Hiển thị menu chính.

3.Nhận lựa chọn của người dùng.

4.Thực hiện xem, chèn, xóa hoặc sắp lại.

5.Nếu nhập sai, in lỗi và quay lại menu.

6.Chọn 5 để thoát.

## **3. Số điểm phải dịch**

Với lộ trình có n điểm.

| Thao tác | Vị trí 1 | Giữa      | Cuối | Big-O |
| --------- | ---------- | ---------- | ----- | ----- |
| Chèn     | n          | Một phần | 0     | O(n)  |
| Xóa      | n - 1      | Một phần | 0     | O(n)  |

## **4. Xoay bằng ba lần đảo**

Lộ trình ban đầu: Kho Quận 1 → Chợ Bến Thành → Nhà thờ Đức Bà → Landmark 81 → Thảo Điền.

Với k = 3.

| Bước             | Lộ trình sau bước                                                           |
| ------------------ | ------------------------------------------------------------------------------- |
| Đảo đoạn đầu | [Chợ Bến Thành, Kho Quận 1, Nhà thờ Đức Bà, Landmark 81, Thảo Điền] |
| Đảo đoạn sau   | [Chợ Bến Thành, Kho Quận 1, Thảo Điền, Landmark 81, Nhà thờ Đức Bà] |
| Đảo cả list     | [Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành] |

Ba lần đảo giúp đưa điểm thứ 3 lên đầu và giữ đúng thứ tự các điểm còn lại.

Số lần đổi chỗ: khoảng n lần, thời gian O(n).

Bộ nhớ phụ: O(1), chỉ dùng biến tạm, không tạo list mới.
