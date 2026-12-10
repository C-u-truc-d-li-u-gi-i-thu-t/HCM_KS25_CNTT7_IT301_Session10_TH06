# Phân tích và thiết kế: màn hình bếp Jollibee

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| Xem màn hình | Chọn `1` | In từng mã và món theo thứ tự cũ đến mới; in số đơn đang hiện trên tối đa 6 | Không có đơn thì chỉ in `Đang hiện 0/6 đơn` |
| Thêm đơn | Chọn `2`, nhập tên món | Bỏ khoảng trắng đầu/cuối, cấp mã `JB` và 3 chữ số, thêm vào cuối hàng đợi | Tên rỗng hoặc dài hơn 40 ký tự: `Lỗi: Tên món phải có từ 1 đến 40 ký tự` |
| Bếp làm xong đơn | Chọn `3`, nhập mã đơn | Xóa đơn khỏi màn hình và báo mã cùng tên món | Mã được chuẩn hóa bằng cách bỏ khoảng trắng và viết hoa. Không tìm thấy: `Lỗi: Đơn <mã> không có trên màn hình` |
| Đo ba cách | Chọn `4` | In thời gian (ms) của list xóa đầu, cắt lát và deque với N = 1.000, 2.000, 4.000 | Không có dữ liệu người dùng nhập ở chức năng này |
| Thoát | Chọn `5` | In `Bếp đóng ca. Tạm biệt!` rồi kết thúc | Lựa chọn khác `1`–`5`: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi quay lại menu |

### Các trường hợp biên

- **Bẫy 1 — Đơn rời màn hình:** chỉ lưu đơn đầu tiên trước khi thêm nếu hàng đợi đã đủ 6. `deque(maxlen=6)` tự loại đơn đó khi thêm đơn mới.
- **Bẫy 2 — Làm xong rồi thêm:** `finish` xóa đơn theo mã; khi thêm sau đó, hàng đợi còn chỗ nên không có đơn nào rời màn hình.
- **Bẫy 3 — Ít hơn N:** `deque(maxlen=N)` giữ nguyên tất cả phần tử đã thêm nếu số phần tử nhỏ hơn N và vẫn giữ thứ tự.
- **Bẫy 4 — Nhập sai:** tên món được `strip()` trước khi kiểm tra độ dài; mã đơn được `strip().upper()`. Dữ liệu sai phát sinh `ValueError`, menu in thông báo và tiếp tục chạy.

## 2. Luồng chương trình

1. Tạo `Board` với `deque(maxlen=6)` và nạp 5 đơn mẫu.
2. Hiện menu, đọc lựa chọn và thực hiện chức năng tương ứng.
3. Khi thêm món, kiểm tra chuỗi sau khi bỏ khoảng trắng. Nếu hợp lệ, ghi nhận đơn cũ nhất (nếu đã đủ 6), tăng bộ đếm, tạo mã rồi thêm vào deque.
4. Khi hoàn tất đơn, chuẩn hóa mã, tìm và xóa đơn đó khỏi deque. Báo lỗi nếu không tìm thấy.
5. Khi đo, chạy cùng số lần thêm `m = 20.000` với từng N và đo thời gian ba cách bằng `timeit`.
6. Lựa chọn `5` kết thúc vòng lặp.

## 3. Ba cách giữ N phần tử gần nhất

Gọi N là kích thước cửa sổ và m là số lần thêm. Phân tích dưới đây xét trường hợp đủ N phần tử; các thao tác append riêng lẻ trên list có chi phí khấu hao O(1).

| Cách | Chi phí mỗi lần thêm | Tổng chi phí m lần thêm |
|---|---:|---:|
| `del items[0]` khi list đầy | O(N) do phải dời phần tử còn lại | O(mN) trong trường hợp xấu nhất |
| `items = items[-N:]` sau mỗi lần thêm | O(N) để tạo lát cắt và sao chép phần tử | O(mN) trong trường hợp xấu nhất |
| `deque(maxlen=N)` | O(1) khấu hao; tự loại phần tử cũ | O(m) |

Số đo trên máy chạy Python 3.12.4; mỗi ô là mili giây. Chương trình lấy lượt nhanh nhất trong ba lần đo để giảm ảnh hưởng của tác vụ nền.

| N | `del items[0]` (ms) | Cắt lát (ms) | Deque (ms) |
|---:|---:|---:|---:|
| 1.000 | 2.7 | 43.9 | 0.6 |
| 2.000 | 5.1 | 77.7 | 0.6 |
| 4.000 | 8.3 | 116.4 | 0.6 |

Khi N tăng gấp đôi, cột `del` lần lượt tăng khoảng 1,9 và 1,6 lần; cắt lát tăng khoảng 1,8 và 1,5 lần. Deque gần như không đổi trong phép đo này. Kết quả thực tế có thể thay đổi theo máy và tải hệ thống; chi phí của thao tác cắt lát cũng tăng theo N vì mỗi lần tạo lát cắt phải sao chép các phần tử đang giữ.

## 4. `finish` và kết luận

`deque.remove(order)` tìm phần tử theo thứ tự nên có độ phức tạp O(N). Với màn hình chỉ có 6 đơn, nhiều nhất phải kiểm tra 6 phần tử; chi phí này nhỏ và cách cài đặt đơn giản, phù hợp với Jollibee.

Nếu N = 100.000, việc xóa đơn tùy ý bằng `deque.remove` có thể phải kiểm tra và dịch chuyển số lượng lớn phần tử, nên mất O(N). Khi đó nên cân nhắc cấu trúc tra cứu theo mã kết hợp với cấu trúc duy trì thứ tự, tùy theo thao tác cần hỗ trợ. Với cửa sổ sự kiện chỉ thêm ở cuối và bỏ cũ nhất ở đầu, `deque(maxlen=N)` vẫn phù hợp.
