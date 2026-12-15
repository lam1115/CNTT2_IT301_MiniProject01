# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---:|---|---|---|
| 1 | ChatGPT | Chưa tạo liên kết chia sẻ; bổ sung liên kết do tài khoản sử dụng tạo nếu cần nộp kèm | Đọc cấu trúc repository, phân tích mã hiện có, hỗ trợ kiểm tra logic, xây dựng bản tham khảo cho các mô-đun và tài liệu phân tích. |

**Lưu ý về quy định AI-0:** README quy định Phần 1 (`ctdl.py`, `lich_sac.py`, `test_cua_toi.py`) không dùng AI. Bản tham khảo trong thư mục này đã được tạo/chỉnh lý với sự hỗ trợ của ChatGPT theo yêu cầu hoàn thiện toàn bộ dự án. Vì vậy, không thể ghi nhận Phần 1 là phần tự thực hiện độc lập hoặc khẳng định đã tuân thủ điều kiện AI-0. Cần kiểm tra quy định của giảng viên và tự viết lại phần AI-0 nếu bài nộp yêu cầu tuyệt đối không sử dụng AI.

## 2. Giữ – sửa – loại bỏ (`ai_thong_ke.py`)

| Hàm | Quyết định | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| `ai_tong_kwh` | Giữ | Danh sách rỗng cho tổng 0; danh sách có kWh 10, 20, 5 cho tổng 35. | Hàm duyệt một lượt, tính tổng đúng và không thay đổi dữ liệu phiên. |
| `ai_bo_phien_xong` | Loại bỏ khỏi luồng sử dụng; giữ nguyên mã gốc để đối chiếu | Hai phiên `xong` liên tiếp và một phiên `dang_sac`: hàm có thể để sót phiên `xong` thứ hai và làm thay đổi list đầu vào. | Không được xóa phần tử của list ngay trong lúc duyệt list đó. Bản thay thế là `bo_phien_xong`. |
| `ai_dem_luot` | Giữ để đối chiếu kết quả; dùng bản tối ưu khi dữ liệu lớn | Dữ liệu `A, B, A, C, B, A` cho kết quả `A: 3`, `B: 2`, `C: 1` đúng thứ tự xuất hiện đầu tiên. | Kết quả đúng nhưng cách tạo list phụ và gọi `count` nhiều lần dẫn đến O(n²). Bản bổ sung `dem_luot_toi_uu` giảm xuống O(n) trung bình. |

## 3. Một trường hợp mã AI sai/chưa đủ và cách phát hiện

**Trường hợp:** hàm `ai_bo_phien_xong` duyệt `ds_phien` và gọi `ds_phien.remove(phien)` ngay trong vòng lặp.

**Dữ liệu kiểm thử:**

```python
ds_phien = [
    {"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"},
    {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "xong"},
    {"bien_so": "51K-333.33", "kwh": 30, "trang_thai": "dang_sac"},
]
```

**Lỗi quan sát được:** sau khi xóa phần tử đầu tiên, các phần tử phía sau dịch sang trái nhưng iterator vẫn chuyển sang vị trí kế tiếp. Phiên `51K-222.22` có trạng thái `xong` có thể bị bỏ qua. Danh sách đầu vào cũng bị sửa trực tiếp, trái với yêu cầu giữ nguyên dữ liệu ban đầu.

**Cách sửa:** tạo list mới chỉ gồm các phiên có `trang_thai` khác `xong` bằng list comprehension trong `bo_phien_xong`. Cách này duyệt đúng một lần, có độ phức tạp O(n), giữ nguyên thứ tự và không làm thay đổi `ds_phien` gốc. Kiểm thử bổ sung xác nhận kết quả chỉ còn `51K-333.33` và list đầu vào vẫn có đủ ba phần tử.

**Kiểm thử thực hiện:** bộ test công khai và test bổ sung chạy bằng `python -m pytest -q`; kết quả trong môi trường thực thi của phiên này: 26 kiểm thử đạt. Kết quả cần được chạy lại trên máy cá nhân trước khi nộp.

