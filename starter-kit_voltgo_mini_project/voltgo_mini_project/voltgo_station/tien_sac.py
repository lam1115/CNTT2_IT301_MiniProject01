"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""

# Mỗi bậc: (số kWh của bậc, đơn giá đồng/kWh); bậc cuối không giới hạn (None).
BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tiền sạc kwh (số nguyên >= 0) theo bảng giá bậc thang, tính bằng đệ quy trên bang_gia.
    Không dùng for, while, comprehension, sum(), map(), reduce().
    Ví dụ: tien_sac(35) = 10*3500 + 20*4000 + 5*4500 = 137500; tien_sac(0) = 0."""
    # HOAN_THIEN
    if not isinstance(kwh, int) or isinstance(kwh, bool) or kwh < 0:
        raise ValueError("kWh phải là số nguyên không âm")

    if not bang_gia:
        if kwh == 0:
            return 0

        raise ValueError("Bảng giá không đủ để tính tiền")

    gioi_han, don_gia = bang_gia[0]

    # Bậc cuối không giới hạn.
    if gioi_han is None:
        return kwh * don_gia

    if gioi_han <= 0:
        raise ValueError("Bậc giá không hợp lệ")

    # Số kWh tính trong bậc hiện tại.
    dung_luong = min(kwh, gioi_han)

    tien_bac_nay = dung_luong * don_gia

    # Số kWh còn lại.
    con_lai = kwh - dung_luong

    if con_lai == 0:
        return tien_bac_nay

    # Đệ quy tính tiền các bậc tiếp theo.
    return tien_bac_nay + tien_sac(con_lai, bang_gia[1:])


def dinh_dang_tien(so_tien):
    """Có sẵn. 137500 -> "137.500đ"."""
    return f"{so_tien:,}".replace(",", ".") + "đ"
