## 1. Phân tích và thiết kế chức năng

### 1.1. make_orders()

- Input: Không có.
- Output: Danh sách 9 đơn hàng mẫu.
- Mỗi đơn gồm mã đơn, trạng thái và số tiền.
- Trả về bản sao để không làm thay đổi dữ liệu mẫu.

Dữ liệu gồm:
- 7 đơn trạng thái MOI.
- 2 đơn trạng thái HUY.
- PC1003 bị gửi trùng 2 lần liền nhau.
- PC1005 bị gửi trùng 3 lần liền nhau.

### 1.2. add_order(orders, code, amount_text)

- Input: Danh sách đơn, mã đơn, số tiền dạng chuỗi.
- Output: Đơn hàng mới được thêm vào cuối danh sách.
- Trạng thái mặc định là MOI.

Điều kiện:
- Mã đơn phải có dạng PC và 4 chữ số.
- Số tiền phải là số nguyên dương.

Ví dụ:

```python
add_order(orders, "pc1007", "75000")
```

Kết quả:

```python
["PC1007", "MOI", 75000]
```

Dữ liệu sai:
- Mã không đúng dạng: `Mã đơn phải có dạng PC và 4 chữ số`.
- Số tiền bằng 0, âm hoặc không phải số nguyên: `Số tiền phải là số nguyên dương`.

### 1.3. cancel_order(orders, code)

- Input: Danh sách đơn và mã đơn.
- Output: Số đơn đã chuyển từ MOI sang HUY.
- Hủy tất cả đơn cùng mã đang ở trạng thái MOI.

Ví dụ:

```python
cancel_order(orders, "pc1005")
```

Kết quả:

```text
3
```

Nếu không có đơn đang chờ:

```text
Không có đơn PC1002 đang chờ
```

### 1.4. compact(orders)

- Input: Danh sách đơn.
- Output: Bộ `(số đơn MOI, số lần gán phần tử vào list)`.
- Dồn đơn MOI lên đầu, giữ thứ tự tương đối của các đơn MOI.
- Đơn HUY được chuyển về cuối.
- Không thay đổi đối tượng list ban đầu.

### 1.5. drop_cancelled(orders)

- Input: Danh sách đơn.
- Output: Số đơn HUY đã xóa.
- Dồn các đơn MOI lên đầu.
- Dùng `del orders[write:]` một lần để cắt phần đuôi.

Ví dụ:

```python
removed = drop_cancelled(orders)
```

Kết quả với dữ liệu mẫu:

```text
2
```

Danh sách còn 7 đơn MOI.

### 1.6. merge_duplicates(orders)

- Input: Danh sách đơn.
- Output: Số đơn trùng đã bỏ.
- Chỉ gộp các đơn có cùng mã và đứng liền nhau.
- Giữ lại đơn đầu tiên của mỗi nhóm.

Ví dụ:

```python
orders = [
    ["A", "MOI", 100],
    ["A", "MOI", 100],
    ["B", "MOI", 200]
]
```

Kết quả:

```python
[
    ["A", "MOI", 100],
    ["B", "MOI", 200]
]
```

Trường hợp `A, B, A`: không gộp vì hai đơn A không đứng liền nhau.

### 1.7. reverse_in_place(orders)

- Input: Danh sách đơn.
- Output: Không cần trả về list mới.
- Đảo thứ tự trực tiếp trên list ban đầu bằng hai chỉ số trái và phải.
- Danh sách rỗng hoặc chỉ có một đơn vẫn xử lý bình thường.

## 2. Chạy tay thuật toán compact()

Danh sách ban đầu:

| Chỉ số | Mã đơn | Trạng thái |
|---:|---|---|
| 0 | PC1001 | MOI |
| 1 | PC1002 | HUY |
| 2 | PC1003 | MOI |
| 3 | PC1003 | MOI |
| 4 | PC1004 | HUY |
| 5 | PC1005 | MOI |
| 6 | PC1005 | MOI |
| 7 | PC1005 | MOI |
| 8 | PC1006 | MOI |

Thuật toán sử dụng:
- `read`: chỉ số đọc.
- `write`: vị trí tiếp theo dành cho đơn MOI.
- Nếu gặp đơn MOI ở vị trí khác write, đổi chỗ với đơn tại write.
- Mỗi lần đổi chỗ có 2 lần gán phần tử vào list.

### Theo dõi từng bước

| read | write trước | Đơn đang đọc | Thao tác | Số gán tích lũy |
|---:|---:|---|---|---:|
| 0 | 0 | PC1001 MOI | Giữ nguyên | 0 |
| 1 | 1 | PC1002 HUY | Bỏ qua | 0 |
| 2 | 1 | PC1003 MOI | Đổi chỗ vị trí 1 và 2 | 2 |
| 3 | 2 | PC1003 MOI | Đổi chỗ vị trí 2 và 3 | 4 |
| 4 | 3 | PC1004 HUY | Bỏ qua | 4 |
| 5 | 3 | PC1005 MOI | Đổi chỗ vị trí 3 và 5 | 6 |
| 6 | 4 | PC1005 MOI | Đổi chỗ vị trí 4 và 6 | 8 |
| 7 | 5 | PC1005 MOI | Đổi chỗ vị trí 5 và 7 | 10 |
| 8 | 6 | PC1006 MOI | Đổi chỗ vị trí 6 và 8 | 12 |

### Kết quả cuối

```python
[
    ["PC1001", "MOI", 120000],
    ["PC1003", "MOI", 89000],
    ["PC1003", "MOI", 89000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1006", "MOI", 310000],
    ["PC1002", "HUY", 45000],
    ["PC1004", "HUY", 230000]
]
```

Kết quả:
- Số đơn MOI: 7.
- Số đơn HUY: 2.
- Số lần gán phần tử vào list: 12.

Thứ tự tương đối của 7 đơn MOI được giữ nguyên.

## 3. So sánh cách xóa đơn HUY

### 3.1. Cách cũ dùng remove trong vòng lặp

```python
for order in orders:
    if order[1] == "HUY":
        orders.remove(order)
```

Nhược điểm:
- Mỗi lần remove phải tìm phần tử và dịch các phần tử phía sau.
- Xóa nhiều đơn gây nhiều lần dịch dữ liệu.
- Có thể bỏ qua phần tử khi sửa list đang duyệt.
- Tổng thời gian có thể đạt O(n²).

Với 200.000 đơn và 100.000 đơn HUY, số phần tử phải dịch có thể lên đến hàng tỷ lượt.

### 3.2. Cách dồn tại chỗ

```python
write = 0

for read in range(len(orders)):
    if orders[read][1] != "HUY":
        if write != read:
            orders[write] = orders[read]
        write += 1

del orders[write:]
```

Ưu điểm:
- Chỉ duyệt danh sách một lượt.
- Giữ thứ tự các đơn MOI.
- Không dùng remove, pop hoặc insert.
- Chỉ cắt phần đuôi một lần.

Độ phức tạp thời gian: O(n).

### 3.3. Vì sao del orders[write:] được chấp nhận?

Trong vòng lặp, chương trình chỉ dồn các đơn MOI lên đầu và ghi đè các vị trí không cần thiết.

Sau khi duyệt xong:
- Các đơn MOI nằm từ vị trí 0 đến write - 1.
- Phần còn lại là vùng đuôi không còn cần thiết.

`del orders[write:]` chỉ được thực hiện một lần sau vòng lặp, không xóa từng phần tử trong lúc duyệt.

Vì vậy thao tác này không gây ra hiện tượng dịch list lặp đi lặp lại như remove trong vòng lặp.

## 4. Độ phức tạp Big-O

Gọi n là số đơn hàng.

| Hàm | Độ phức tạp | Giải thích |
|---|---|---|
| make_orders | O(n) | Sao chép danh sách mẫu |
| add_order | O(1) trung bình | Thêm một đơn vào cuối |
| cancel_order | O(n) | Duyệt toàn bộ đơn |
| compact | O(n) | Duyệt một lượt |
| drop_cancelled | O(n) | Dồn đơn và cắt đuôi |
| merge_duplicates | O(n) | So sánh các đơn liền kề |
| reverse_in_place | O(n) | Đổi chỗ khoảng n/2 cặp |

Bộ nhớ phụ của các thao tác dọn danh sách là O(1), không tính dữ liệu đầu vào.

## 5. Luồng chương trình

1. Khởi tạo danh sách 9 đơn bằng `make_orders()`.
2. Hiển thị menu chính.
3. Nhận lựa chọn của người dùng.
4. Chọn 1: hiển thị danh sách đơn và tổng số đơn.
5. Chọn 2:
   - Nhập mã đơn.
   - Nhập số tiền.
   - Kiểm tra dữ liệu.
   - Thêm đơn mới hoặc hiển thị lỗi.
6. Chọn 3:
   - Nhập mã đơn.
   - Hủy tất cả đơn cùng mã đang MOI.
   - Nếu không có đơn phù hợp thì hiển thị lỗi.
7. Chọn 4:
   - Hiển thị menu phụ.
   - Chọn 1 để bỏ đơn HUY.
   - Chọn 2 để gộp đơn trùng liền nhau.
   - Chọn 3 để đảo thứ tự danh sách.
   - Nếu lựa chọn sai thì thông báo lỗi và quay lại menu chính.
8. Chọn 5:
   - Hiển thị lời chào.
   - Kết thúc chương trình.
9. Nếu menu chính sai, hiển thị lỗi và tiếp tục vòng lặp.
