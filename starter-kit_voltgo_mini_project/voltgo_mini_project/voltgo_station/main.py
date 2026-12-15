"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""

from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    # HOAN_THIEN
    tram = TramSac()
    lich = LichSac()

    print(MENU)
    while True:
        try:
            chon = input("Chọn chức năng (0-10): ").strip()
            if chon == "0":
                print("Tạm biệt!")
                break

            elif chon == "1":
                bs = input("Nhập biển số: ")
                pin = input("Nhập mức pin (%): ")

                loai, bs = tram.xe_den(bs, pin)

                if loai == "uu_tien":
                    print(f"Đã xếp {bs} vào hàng ưu tiên.")
                else:
                    print(f"Đã xếp {bs} vào hàng thường.")

            elif chon == "2":
                bs = tram.goi_xe()
                if bs is None:
                    print("Không có xe đang chờ.")
                else:
                    print(f"Mời xe {bs} vào trụ sạc.")

            elif chon == "3":
                bs = input("Nhập biển số xe: ")
                if tram.roi_hang(bs):
                    print(f"Đã cho xe {bs.strip().upper()} rời hàng chờ.")
                else:
                    print("Không tìm thấy xe trong hàng chờ.")

            elif chon == "4":
                uu = tram.hang_uu_tien.to_list()
                thuong = tram.hang_thuong.to_list()

                print(f"Ưu tiên ({len(uu)}): {noi(uu)}")
                print(f"Thường ({len(thuong)}): {noi(thuong)}")

            elif chon == "5":
                bs = input("Nhập biển số xe: ")
                lich.dat_lich(bs)

                print(f"Đã đặt lịch cho {bs}.")

            elif chon == "6":
                bs = input("Nhập biển số xe: ")
                if lich.huy_lich(bs):
                    print(f"Đã huỷ lịch của {bs}.")
                else:
                    print(f"Không tìm thấy lịch của {bs}.")

            elif chon == "7":
                bs = lich.hoan_tac()
                if bs is None:
                    print("Không có thao tác để hoàn tác.")
                else:
                    print(f"Đã hoàn tác thao tác của {bs}.")

                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif chon == "8":
                bs = lich.lam_lai()
                if bs is None:
                    print("Không có thao tác để làm lại.")
                else:
                    print(f"Đã làm lại thao tác của {bs}.")

            elif chon == "9":
                raw = input("Nhập số kWh: ")
                try:
                    kwh = int(raw)

                    print(f"Tiền sạc {kwh} kWh: " f"{dinh_dang_tien(tien_sac(kwh))}")

                except ValueError as e:
                    print(str(e))

            elif chon == "10":
                print("Đang đo hiệu năng...")
                ket_qua = do_goi_het((1000, 5000, 10000))
                for n, a, b, c in ket_qua:
                    print(
                        f"{n}: list={a} ms | " f"LinkedQueue={b} ms | " f"deque={c} ms"
                    )

            else:
                print("Lựa chọn không hợp lệ, " "vui lòng nhập số từ 0 đến 10.")

        except (ValueError, IndexError) as e:
            print(str(e))

        except (EOFError, KeyboardInterrupt):
            print("Tạm biệt!")
            break

        print()


if __name__ == "__main__":
    main()
