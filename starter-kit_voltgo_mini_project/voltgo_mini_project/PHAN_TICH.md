# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Vũ Trần Lâm
- **Lớp:** CNTT2
- **Link repository: **
- **Máy đo:** Số đo tham khảo trong môi trường chạy kiểm thử của phiên thực hiện: Linux x86_64; CPU không được hệ thống container cung cấp thông tin.
- **Phiên bản Python đo tham khảo:** Python 3.13.5.

> Ghi chú: README của repository cho biết SRS đầy đủ nằm trong tệp DOCX/PDF đính kèm, nhưng tệp SRS không có trong cây repository được cung cấp. Phân tích và triển khai dưới đây dựa trên README, docstring trong mã nguồn và `test_cong_khai.py`. Số đo ở mục 3 là số đo trong môi trường thực thi của phiên này, không đại diện cho máy cá nhân; cần chạy chức năng 10 trên máy thực hiện để thay bằng số liệu cuối cùng.

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng                                | Cấu trúc đã chọn                                                              | Thao tác chính và Big-O                                                                                       | Lý do chọn                                                                                                                          | Phương án đã loại và vì sao                                                                                       |
| ---------------------------------------- | ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Hàng xe chờ (FR-01, FR-05)               | Hai `LinkedQueue`: một hàng ưu tiên và một hàng thường                        | `enqueue`, `dequeue`, `peek`, `size`: O(1); `to_list`: O(n)                                                   | Hàng đợi liên kết đơn giữ đúng FIFO. Có `head` và `tail` nên thêm cuối, lấy đầu đều không phải dịch chuyển phần tử.                 | Dùng list với `pop(0)` vì mỗi lần lấy đầu phải dịch chuyển các phần tử còn lại, O(n).                             |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` và biến đếm `_lien_tiep`                                    | `goi_xe`: O(1)                                                                                                | Biến đếm ghi nhận số xe ưu tiên được gọi liên tiếp. Khi đạt 3 và còn xe thường, lượt kế tiếp gọi một xe thường rồi đặt bộ đếm về 0. | Dùng cách sắp xếp lại toàn bộ danh sách sau mỗi lượt vì tốn thao tác không cần thiết và làm phức tạp thứ tự FIFO. |
| Xe rời hàng chờ (FR-07)                  | `LinkedQueue.roi_hang(value)`                                                 | O(n)                                                                                                          | Duyệt node từ đầu đến cuối, bỏ node đầu tiên khớp biển số và nối lại liên kết. Có xử lý riêng khi xóa head hoặc tail.               | Chuyển hàng đợi sang list để xóa phần tử vì phải sao chép dữ liệu và làm mất lợi ích của hàng đợi liên kết.       |
| Lịch sạc có Hoàn tác, Làm lại (FR-03)    | `list` lưu thứ tự lịch; hai `LinkedStack` lưu lịch sử và thao tác chờ làm lại | Đặt lịch O(n) do kiểm tra trùng; hủy O(n); hoàn tác/làm lại O(n) trong trường hợp phải xóa hoặc chèn vào list | List giữ thứ tự lịch và hỗ trợ khôi phục đúng vị trí cũ. Stack phù hợp với nguyên tắc LIFO: thao tác mới nhất được hoàn tác trước.  | Chỉ dùng một stack vì không thể tách lịch sử thao tác đã thực hiện với các thao tác đang chờ làm lại.             |
| Danh sách 5 xe vừa gọi (FR-06)           | `collections.deque(maxlen=5)`                                                 | Thêm cuối O(1); đọc toàn bộ O(5) = O(1)                                                                       | Tự động loại phần tử cũ nhất khi thêm phần tử thứ sáu, giữ đúng năm xe gần nhất.                                                    | List không giới hạn vì phải tự xóa phần tử đầu và có thể khiến danh sách tăng không giới hạn.                     |
| Tính tiền theo bậc (FR-08)               | List các bậc giá và hàm đệ quy                                                | O(k), với k là số bậc giá; độ sâu đệ quy O(k)                                                                 | Mỗi lần gọi xử lý một bậc, tính phần kWh thuộc bậc đó rồi chuyển phần còn lại sang bậc tiếp theo.                                   | Vòng lặp, comprehension, `sum`, `map`, `reduce` vì phần yêu cầu quy định phải dùng đệ quy.                        |

### Nguyên tắc điều phối hàng chờ

- Pin nhỏ hơn 20%: đưa xe vào hàng ưu tiên.
- Pin từ 20% đến 100%: đưa xe vào hàng thường.
- Mỗi hàng giữ nguyên thứ tự xe đến trước được gọi trước.
- Khi còn cả hai hàng, tối đa ba xe ưu tiên được gọi liên tiếp; lượt kế tiếp gọi một xe thường.
- Nếu hàng thường rỗng, xe ưu tiên vẫn được gọi để không làm trạm dừng hoạt động. Nếu hàng ưu tiên rỗng, xe thường được gọi ngay.

## 2. Độ phức tạp các phương thức

| Phương thức                       | Big-O (xấu nhất) | Lý do                                                                                             |
| --------------------------------- | ---------------- | ------------------------------------------------------------------------------------------------- |
| `LinkedQueue.enqueue`             | O(1)             | Nối node mới vào `tail` và cập nhật `tail`.                                                       |
| `LinkedQueue.dequeue`             | O(1)             | Lấy `head`, chuyển `head` sang node kế tiếp và cập nhật `tail` nếu hàng rỗng.                     |
| `LinkedQueue.roi_hang`            | O(n)             | Trong trường hợp xấu nhất phải duyệt toàn bộ n node mới tìm thấy hoặc kết luận không có giá trị.  |
| `LichSac.huy_lich`                | O(n)             | Tìm vị trí biển số trong list và dịch chuyển phần tử sau vị trí bị xóa.                           |
| `LichSac.hoan_tac` (thao tác hủy) | O(n)             | Khôi phục lịch bằng `list.insert(vi_tri, bien_so)`, có thể phải dịch chuyển các phần tử phía sau. |
| `LichSac.hoan_tac` (thao tác đặt) | O(n)             | `list.remove` phải tìm phần tử và dịch chuyển các phần tử phía sau.                               |
| `LichSac.lam_lai`                 | O(n)             | Làm lại thao tác hủy cần xóa ở vị trí đã lưu trong list.                                          |
| `TramSac.xe_den`                  | O(n)             | Kiểm tra biển số đã tồn tại bằng cách duyệt dữ liệu của hai hàng chờ.                             |
| `TramSac.goi_xe`                  | O(1)             | Chọn hàng theo bộ đếm rồi gọi `dequeue`; cập nhật deque lịch sử gần đây.                          |
| `TramSac.roi_hang`                | O(n)             | Tìm và bỏ biển số trong hàng ưu tiên, sau đó mới xét hàng thường.                                 |
| `TramSac.so_xe_cho`               | O(1)             | Đọc hai biến đếm `_size` đã được duy trì trong mỗi hàng đợi.                                      |

## 3. Số đo hiệu năng (chức năng 10)

Hàm `do_goi_het(cac_n)` dựng sẵn list, `LinkedQueue` và deque trước khi đo. Phần tính giờ chỉ bao gồm việc lấy hết phần tử: `list.pop(0)`, `LinkedQueue.dequeue()` và `deque.popleft()`. Mỗi cách được đo một lần với `timeit`, sau đó đổi giây sang mili giây và làm tròn một chữ số thập phân.

**Số đo tham khảo từ môi trường thực thi trong phiên này:**

|      n | `list.pop(0)` (ms) | `LinkedQueue.dequeue()` (ms) | `deque.popleft()` (ms) |
| -----: | -----------------: | ---------------------------: | ---------------------: |
|  1.000 |                0,1 |                          0,1 |                    0,0 |
|  5.000 |                1,3 |                          0,7 |                    0,1 |
| 10.000 |                4,9 |                          1,4 |                    0,2 |

**Lệnh đo lại trên máy thực hiện:** mở terminal tại `voltgo_station`, chạy `py main.py`, chọn chức năng `10`. Thay bảng tham khảo bằng kết quả hiển thị trên máy cá nhân trước khi nộp; thời gian thực tế thay đổi theo CPU, hệ điều hành và tải hệ thống.

**Nhận xét:** `list.pop(0)` phải dịch chuyển các phần tử còn lại sau mỗi lần lấy đầu nên tổng thời gian tăng theo O(n²); khi n tăng gấp đôi, thời gian có xu hướng tăng gần bốn lần. `LinkedQueue.dequeue()` và `deque.popleft()` chỉ cập nhật đầu cấu trúc nên tổng thời gian lấy hết n phần tử là O(n), có xu hướng tăng gần hai lần khi n gấp đôi. Đo đạc thực tế có thể lệch khỏi tỷ lệ lý thuyết do chi phí tạo node, cấp phát bộ nhớ và tải hệ thống. Với hàng chờ của VoltGo, `LinkedQueue` phù hợp yêu cầu cấu trúc dữ liệu liên kết; `deque` có tốc độ tốt và được dùng cho danh sách năm xe gần đây.

## 4. Phân tích mã do AI sinh (`ai_thong_ke.py`)

| Hàm                             | Đúng/Sai với yêu cầu                                         | Big-O                           | Giải thích                                                                                                                                                  |
| ------------------------------- | ------------------------------------------------------------ | ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ai_tong_kwh`                   | Đúng với dữ liệu phiên có khóa `kwh` hợp lệ                  | O(n)                            | Duyệt mỗi phiên đúng một lần, cộng kWh và không sửa danh sách đầu vào.                                                                                      |
| `ai_bo_phien_xong`              | Sai                                                          | O(n²) trong trường hợp xấu nhất | Hàm xóa phần tử khỏi chính list đang duyệt. Khi có hai phiên `xong` đứng liền nhau, phần tử tiếp theo có thể bị bỏ qua; đồng thời list đầu vào bị thay đổi. |
| `ai_dem_luot`                   | Đúng kết quả và thứ tự xuất hiện đầu tiên, nhưng chưa tối ưu | O(n²)                           | Mỗi biển số lại tạo list biển số đã có và gọi `count`, đều có thể duyệt nhiều phần tử.                                                                      |
| `bo_phien_xong` (bản sửa)       | Đúng                                                         | O(n)                            | Dùng list comprehension tạo list mới, giữ thứ tự phiên chưa xong và không thay đổi list ban đầu.                                                            |
| `dem_luot_toi_uu` (bản bổ sung) | Đúng                                                         | O(n) trung bình                 | Dùng dictionary để đếm và list để ghi nhận thứ tự xuất hiện đầu tiên.                                                                                       |

### Dữ liệu kiểm chứng

Với dữ liệu trạng thái liên tiếp `xong`, `xong`, `dang_sac`, hàm `ai_bo_phien_xong` xóa phần tử đầu trong lúc duyệt; iterator chuyển sang vị trí kế tiếp nên phiên `xong` thứ hai có thể còn lại. Ngoài ra, list gốc bị rút ngắn. Bản `bo_phien_xong` được kiểm tra bằng cùng dữ liệu và trả đúng phiên `dang_sac`, trong khi số lượng phần tử của list gốc vẫn giữ nguyên.
