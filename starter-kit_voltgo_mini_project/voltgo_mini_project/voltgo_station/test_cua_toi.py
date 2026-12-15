"""Các kiểm thử bổ sung cho cấu trúc dữ liệu và lịch sạc."""

import pytest

from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac
from tram_sac import TramSac
from tien_sac import tien_sac
from ai_thong_ke import bo_phien_xong, dem_luot_toi_uu


def test_queue_rong_va_thao_tac_co_ban():
    queue = LinkedQueue()
    assert queue.is_empty() is True
    assert queue.size() == 0
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        queue.peek()
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        queue.dequeue()


def test_queue_fifo_va_peek_khong_lay_phan_tu():
    queue = LinkedQueue()
    queue.enqueue("A")
    queue.enqueue("B")
    assert queue.peek() == "A"
    assert queue.size() == 2
    assert queue.dequeue() == "A"
    assert queue.dequeue() == "B"
    assert queue.is_empty() is True


def test_queue_roi_hang_dau_giua_cuoi_va_khong_co():
    queue = LinkedQueue()
    for value in ["A", "B", "C"]:
        queue.enqueue(value)
    assert queue.roi_hang("A") is True
    assert queue.roi_hang("B") is True
    assert queue.roi_hang("C") is True
    assert queue.roi_hang("X") is False
    assert queue.to_list() == []
    assert queue.head is None
    assert queue.tail is None


def test_queue_xoa_tail_roi_enqueue_tiep():
    queue = LinkedQueue()
    queue.enqueue(1)
    queue.enqueue(2)
    assert queue.roi_hang(2) is True
    queue.enqueue(3)
    assert queue.to_list() == [1, 3]
    assert queue.tail.value == 3


def test_stack_lifo_peek_va_clear():
    stack = LinkedStack()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    assert stack.peek() == 3
    assert stack.pop() == 3
    assert stack.pop() == 2
    assert stack.size() == 1
    stack.clear()
    assert stack.is_empty() is True
    assert stack.size() == 0


def test_stack_rong_bao_loi_dung():
    stack = LinkedStack()
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        stack.pop()
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        stack.peek()


def test_lich_dat_huy_va_hoan_tac_dung_vi_tri():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.dat_lich("C")
    assert lich.huy_lich("B") is True
    assert lich.ds_lich == ["A", "C"]
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C"]


def test_lich_lam_lai_thao_tac_huy():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.huy_lich("A")
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == ["A", "B"]
    assert lich.lam_lai() == "A"
    assert lich.ds_lich == ["B"]


def test_lich_thao_tac_moi_xoa_nhanh_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.hoan_tac()
    lich.dat_lich("B")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["B"]


def test_lich_trung_va_huy_khong_ton_tai():
    lich = LichSac()
    lich.dat_lich("A")
    with pytest.raises(ValueError, match="Xe đã có lịch sạc"):
        lich.dat_lich("A")
    assert lich.huy_lich("B") is False
    assert lich.ds_lich == ["A"]


def test_tram_goi_xen_ke_sau_ba_xe_uu_tien():
    tram = TramSac()
    for bien_so in ["51K-111.11", "51K-222.22", "51K-333.33", "51K-444.44"]:
        tram.xe_den(bien_so, "10")
    tram.xe_den("30A-111.22", "80")
    assert [tram.goi_xe() for _ in range(5)] == [
        "51K-111.11", "51K-222.22", "51K-333.33", "30A-111.22", "51K-444.44"
    ]


def test_tram_pin_va_bien_so_khong_hop_le():
    tram = TramSac()
    with pytest.raises(ValueError, match="Biển số không hợp lệ"):
        tram.xe_den("sai", "10")
    with pytest.raises(ValueError, match="Pin phải là số nguyên từ 0 đến 100"):
        tram.xe_den("51K-111.11", "101")
    with pytest.raises(ValueError, match="Pin phải là số nguyên từ 0 đến 100"):
        tram.xe_den("51K-111.11", "15.5")


def test_tram_xe_trung_roi_hang_va_dem():
    tram = TramSac()
    tram.xe_den("51k-111.11", "15")
    with pytest.raises(ValueError, match="Xe đã có trong hàng chờ"):
        tram.xe_den("51K-111.11", "80")
    assert tram.so_xe_cho() == (1, 0)
    assert tram.roi_hang("51K-111.11") is True
    assert tram.so_xe_cho() == (0, 0)
    assert tram.roi_hang("51K-111.11") is False


def test_tien_sac_cac_moc_bac_gia():
    assert tien_sac(0) == 0
    assert tien_sac(10) == 35000
    assert tien_sac(11) == 39000
    assert tien_sac(30) == 115000
    assert tien_sac(35) == 137500


def test_tien_sac_bang_gia_tuy_chinh_va_du_lieu_sai():
    assert tien_sac(5, [(3, 100), (None, 200)]) == 700
    with pytest.raises(ValueError):
        tien_sac(-1)
    with pytest.raises(ValueError):
        tien_sac(1.5)


def test_bo_phien_xong_khong_sua_danh_sach_goc_va_khong_bo_sot():
    ds = [
        {"bien_so": "A", "kwh": 1, "trang_thai": "xong"},
        {"bien_so": "B", "kwh": 2, "trang_thai": "xong"},
        {"bien_so": "C", "kwh": 3, "trang_thai": "dang_sac"},
    ]
    ket_qua = bo_phien_xong(ds)
    assert [phien["bien_so"] for phien in ket_qua] == ["C"]
    assert len(ds) == 3


def test_dem_luot_toi_uu_giu_thu_tu_xuat_hien():
    assert dem_luot_toi_uu(["A", "B", "A", "C", "B", "A"]) == [
        ("A", 3), ("B", 2), ("C", 1)
    ]
