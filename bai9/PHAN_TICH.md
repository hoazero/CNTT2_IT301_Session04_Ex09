# PHÂN TÍCH BÀI TẬP: THEO DÕI CHUỖI NGÀY MUA HÀNG – BÁCH HÓA XANH

## 1. Mô tả bài toán

Xây dựng chương trình theo dõi lịch sử ngày mua hàng của khách hàng tại Bách Hóa Xanh. Chương trình có nhiệm vụ xác định:

- Chuỗi ngày mua hàng liên tiếp dài nhất.
- Chuỗi ngày mua hàng liên tiếp hiện tại.
- Tổng điểm thưởng khách hàng nhận được.

Một ngày được tính là liên tiếp nếu cách ngày mua trước đó đúng một ngày.

Điểm thưởng được tính theo số ngày trong chuỗi liên tiếp, tối đa 7 điểm mỗi ngày. Khi chuỗi dài hơn 7 ngày, mỗi ngày tiếp theo vẫn chỉ được cộng tối đa 7 điểm.

## 2. Phân tích đầu vào và đầu ra

### 2.1. Đầu vào

| Dữ liệu | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|
| `days` | List | Danh sách các ngày khách hàng mua hàng |
| `k` | Integer | Số ngày gần nhất cần hiển thị |
| `new_date` | Date | Ngày mua hàng mới cần ghi nhận |
| `n` | Integer | Số lượng ngày dùng để kiểm tra hiệu năng |

### 2.2. Đầu ra

| Hàm | Kết quả |
|---|---|
| `make_days(n)` | Tạo danh sách ngày mua hàng mẫu |
| `report_slow(days)` | Trả về chuỗi dài nhất, chuỗi hiện tại và tổng điểm thưởng bằng phương pháp đệ quy |
| `report_fast(days)` | Trả về kết quả giống `report_slow` bằng phương pháp lặp tối ưu |
| `main.py` | Hiển thị menu và xử lý các chức năng của chương trình |

### 2.3. Trường hợp dữ liệu đặc biệt

| Trường hợp | Kết quả mong đợi |
|---|---|
| Danh sách rỗng | `(0, 0, 0)` |
| Chỉ có một ngày | `(1, 1, 1)` |
| Các ngày liên tiếp | Chuỗi hiện tại và chuỗi dài nhất tăng tương ứng |
| Có ngày bị gián đoạn | Chuỗi hiện tại được đặt lại về 1 |
| Chuỗi dài hơn 7 ngày | Điểm mỗi ngày không vượt quá 7 |
| Ngày nhập sai định dạng | Thông báo lỗi, không làm chương trình dừng đột ngột |

## 3. Phân tích giải pháp đệ quy – report_slow

### 3.1. Nguyên lý hoạt động

Hàm `report_slow` sử dụng phương pháp đệ quy để xử lý danh sách ngày mua hàng.

Mỗi lần gọi hàm, chương trình xử lý một phần danh sách rồi tiếp tục gọi lại chính nó với phần dữ liệu còn lại.

Quá trình tiếp tục cho đến khi danh sách không còn phần tử cần xử lý.

### 3.2. Độ phức tạp

Giả sử danh sách có `n` ngày:

- **Độ phức tạp thời gian:** Có thể đạt O(n²) nếu mỗi lần gọi hàm sử dụng thao tác cắt danh sách (`days[1:]`). Việc cắt danh sách tạo ra một danh sách mới và sao chép các phần tử còn lại.
- **Độ phức tạp bộ nhớ:** Có thể đạt O(n²) đối với tổng lượng dữ liệu của các danh sách con được tạo ra. Ngoài ra, các lần gọi đệ quy còn sử dụng O(n) khung ngăn xếp.

### 3.3. Hạn chế

- Tốn thời gian khi số lượng ngày mua hàng tăng.
- Tạo nhiều danh sách trung gian nếu sử dụng thao tác cắt danh sách.
- Có thể gây lỗi `RecursionError` khi số lần gọi đệ quy vượt quá giới hạn của Python.
- Không phù hợp với dữ liệu có số lượng phần tử rất lớn.

## 4. Phân tích giải pháp tối ưu – report_fast

### 4.1. Ý tưởng

Thay vì gọi đệ quy, `report_fast` sử dụng một vòng lặp duyệt danh sách ngày mua hàng đúng một lần.

Chương trình sử dụng các biến để lưu trạng thái:

| Biến | Ý nghĩa |
|---|---|
| `current_streak` | Số ngày liên tiếp của chuỗi hiện tại |
| `longest_streak` | Độ dài chuỗi liên tiếp dài nhất |
| `previous_day` | Ngày mua hàng được xử lý trước đó |
| `total_points` | Tổng điểm thưởng tích lũy |

### 4.2. Các bước xử lý

1. Khởi tạo các biến đếm và kết quả bằng 0.
2. Duyệt lần lượt từng ngày trong danh sách.
3. Nếu ngày hiện tại liên tiếp với ngày trước đó, tăng `current_streak` lên 1.
4. Nếu không liên tiếp, đặt lại `current_streak` bằng 1.
5. Cập nhật `longest_streak` nếu chuỗi hiện tại dài hơn chuỗi dài nhất trước đó.
6. Cộng điểm thưởng bằng giá trị nhỏ hơn giữa `current_streak` và 7.
7. Lưu ngày hiện tại vào `previous_day`.
8. Sau khi duyệt hết danh sách, trả về bộ ba kết quả.

### 4.3. Công thức tính điểm

Điểm thưởng của mỗi ngày được tính theo công thức:

`điểm ngày hiện tại = min(số ngày liên tiếp hiện tại, 7)`

Tổng điểm thưởng:

`total_points = tổng điểm của tất cả các ngày`

Ví dụ với 10 ngày mua hàng liên tiếp:

`1 + 2 + 3 + 4 + 5 + 6 + 7 + 7 + 7 + 7 = 49`

### 4.4. Độ phức tạp

Với danh sách có `n` phần tử:

- **Độ phức tạp thời gian:** O(n), vì chương trình chỉ duyệt danh sách một lần.
- **Độ phức tạp bộ nhớ phụ:** O(1), vì chỉ sử dụng một số biến để lưu trạng thái, không tạo danh sách phụ có kích thước phụ thuộc vào `n`.

### 4.5. Ưu điểm

- Xử lý nhanh hơn khi dữ liệu lớn.
- Không sử dụng đệ quy nên tránh được lỗi `RecursionError` do số lượng ngày quá lớn.
- Không làm thay đổi danh sách đầu vào.
- Sử dụng ít bộ nhớ phụ.
- Dễ kiểm tra và bảo trì.

## 5. So sánh hai giải pháp

| Tiêu chí | report_slow | report_fast |
|---|---|---|
| Phương pháp | Đệ quy | Vòng lặp |
| Thời gian | Có thể O(n²) | O(n) |
| Bộ nhớ phụ | Có thể O(n²) nếu cắt danh sách | O(1) |
| Nguy cơ RecursionError | Có | Không do độ sâu đệ quy |
| Dữ liệu lớn | Không phù hợp | Phù hợp |
| Độ phức tạp triển khai | Cao hơn | Thấp hơn |

**Kết luận:** `report_fast` là giải pháp phù hợp hơn để xử lý lịch sử mua hàng có số lượng ngày lớn vì có độ phức tạp thời gian tuyến tính và không phụ thuộc vào giới hạn đệ quy.

## 6. Nghiên cứu đệ quy đuôi

### 6.1. Khái niệm

Đệ quy đuôi (Tail Recursion) là dạng đệ quy mà lời gọi đệ quy là thao tác cuối cùng được thực hiện trong hàm.

Kết quả của lần gọi tiếp theo được trả về trực tiếp, không cần thực hiện thêm phép tính sau khi lời gọi đệ quy kết thúc.

### 6.2. Ví dụ minh họa

```python
def count_down(n):
    if n <= 0:
        return

    print(n)
    return count_down(n - 1)


count_down(5)
```

Trong ví dụ trên, lời gọi `count_down(n - 1)` là thao tác cuối cùng của hàm.

### 6.3. Vì sao đệ quy đuôi vẫn có thể gây tràn ngăn xếp trong Python?

Mặc dù lời gọi đệ quy nằm ở cuối hàm, Python không tự động tối ưu đệ quy đuôi theo cách loại bỏ các khung gọi hàm cũ.

Mỗi lần gọi hàm vẫn tạo thêm một khung thực thi trên ngăn xếp. Khi số lần gọi vượt quá giới hạn đệ quy, chương trình có thể phát sinh lỗi `RecursionError`.

Có thể sử dụng thư viện `sys` để xem giới hạn đệ quy hiện tại:

```python
import sys

print(sys.getrecursionlimit())
```

Không nên tùy tiện tăng giới hạn bằng `sys.setrecursionlimit()` lên một giá trị quá lớn. Giới hạn an toàn phụ thuộc vào nền tảng và việc đặt giá trị quá cao có thể gây lỗi nghiêm trọng, thậm chí làm chương trình bị dừng đột ngột.

### 6.4. Thí nghiệm

Trong file `nghien_cuu.py`, thực hiện các bước:

1. In giới hạn đệ quy hiện tại bằng `sys.getrecursionlimit()`.
2. Tạo dữ liệu gồm 5.000 ngày liên tiếp.
3. Gọi hàm đệ quy đuôi để tính chuỗi ngày liên tiếp.
4. Quan sát lỗi `RecursionError` nếu số lần gọi vượt quá giới hạn.
5. Sử dụng giải pháp lặp `report_fast` để xử lý cùng dữ liệu.
6. So sánh kết quả và khả năng xử lý của hai phương pháp.

Kết quả mong đợi: phương pháp đệ quy có thể gặp `RecursionError`, trong khi phương pháp lặp vẫn xử lý được dữ liệu lớn mà không cần tăng giới hạn đệ quy.

## 7. Kiểm thử chương trình

File `kiem_tra.py` được sử dụng để kiểm tra tính đúng đắn và hiệu năng của chương trình.

Các nhóm kiểm thử cần thực hiện:

| STT | Nội dung kiểm thử | Kết quả mong đợi |
|---|---|---|
| 1 | Danh sách rỗng | Trả về `(0, 0, 0)` |
| 2 | Chỉ có một ngày | Trả về `(1, 1, 1)` |
| 3 | Các ngày liên tiếp | Tính đúng chuỗi và điểm |
| 4 | Ngày bị gián đoạn | Đặt lại chuỗi hiện tại |
| 5 | Chuỗi dài hơn 7 ngày | Mỗi ngày tối đa 7 điểm |
| 6 | So sánh hai giải pháp trên dữ liệu ngẫu nhiên | Hai giải pháp trả về kết quả giống nhau |
| 7 | Dữ liệu lớn | `report_fast` xử lý nhanh và không làm thay đổi dữ liệu |
| 8 | Dữ liệu nhập sai | Hiển thị thông báo lỗi phù hợp |

Ngoài ra, cần kiểm tra các chức năng trên menu:

- Hiển thị lịch sử mua hàng.
- Ghi nhận ngày mua hàng mới.
- Thống kê chuỗi ngày và điểm thưởng.
- Benchmark hai giải pháp.
- Thoát chương trình.

## 8. Đo hiệu năng

Sử dụng hàm `benchmark` để đo thời gian thực thi của hai giải pháp với các kích thước dữ liệu khác nhau.

Bảng dưới đây cần được điền bằng kết quả đo thực tế khi chạy chương trình trên máy tính của người thực hiện.

| Số lượng ngày | Thời gian report_slow | Thời gian report_fast |
|---:|---:|---:|
| 200 | Điền kết quả thực tế | Điền kết quả thực tế |
| 400 | Điền kết quả thực tế | Điền kết quả thực tế |
| 800 | Điền kết quả thực tế | Điền kết quả thực tế |

Với dữ liệu 3.000 ngày, cần kiểm tra khả năng xảy ra `RecursionError` của giải pháp đệ quy.

### Nhận xét

Khi số lượng ngày tăng, thời gian chạy của giải pháp đệ quy có thể tăng nhanh do phải tạo và xử lý nhiều danh sách con.

Ngược lại, giải pháp tối ưu chỉ duyệt danh sách một lần nên thời gian thực thi tăng gần tuyến tính theo số lượng phần tử.

**Lưu ý:** Không sử dụng số liệu minh họa thay cho kết quả đo thực tế. Khi hoàn thành, cần ghi lại phiên bản Python và cấu hình máy tính để kết quả benchmark có thể được đối chiếu.

## 9. Kết luận

Qua bài tập, có thể thấy việc lựa chọn thuật toán ảnh hưởng trực tiếp đến hiệu năng của chương trình.

Giải pháp đệ quy `report_slow` giúp minh họa cách chia nhỏ bài toán và sử dụng lời gọi hàm. Tuy nhiên, giải pháp này có hạn chế về thời gian xử lý, bộ nhớ và giới hạn độ sâu đệ quy.

Giải pháp lặp `report_fast` khắc phục được những hạn chế đó bằng cách duyệt dữ liệu một lần, sử dụng các biến để theo dõi trạng thái và tính toán kết quả trực tiếp.

Vì vậy, `report_fast` là lựa chọn phù hợp hơn khi triển khai chức năng theo dõi chuỗi ngày mua hàng trong thực tế.

## 10. Tài liệu tham khảo

1. Python Software Foundation, tài liệu thư viện `sys`: https://docs.python.org/3/library/sys.html
2. Python Software Foundation, tài liệu về xử lý ngoại lệ trong Python: https://docs.python.org/3/c-api/exceptions.html
3. Guido van Rossum, *Tail Recursion Elimination*: https://neopythonic.blogspot.com/2009/04/tail-recursion-elimination.html
4. Al Sweigart, *The Recursive Book of Recursion*: https://inventwithpython.com/recursion/chapter8.html