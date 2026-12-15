"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""

import timeit
from collections import deque
from ctdl import LinkedQueue


def _lay_list(ds):
    """Lấy hết phần tử đầu danh sách."""

    while ds:
        ds.pop(0)


def _lay_linked(q):
    """Lấy hết phần tử trong LinkedQueue."""

    while not q.is_empty():
        q.dequeue()


def _lay_deque(q):
    """Lấy hết phần tử đầu deque."""

    while q:
        q.popleft()


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân.
    """
    # HOAN_THIEN
    ket_qua = []

    for n in cac_n:

        if not isinstance(n, int) or isinstance(n, bool) or n < 0:
            raise ValueError("Kích thước phải là số nguyên không âm")

        # Chuẩn bị dữ liệu trước khi đo.
        ds = list(range(n))

        hang_lien_ket = LinkedQueue()
        hang_deque = deque()

        for i in range(n):
            hang_lien_ket.enqueue(i)
            hang_deque.append(i)

        # Đo thời gian lấy hết phần tử.
        ms_list = timeit.timeit(lambda: _lay_list(ds), number=1) * 1000

        ms_linked = timeit.timeit(lambda: _lay_linked(hang_lien_ket), number=1) * 1000

        ms_deque = timeit.timeit(lambda: _lay_deque(hang_deque), number=1) * 1000

        ket_qua.append((n, round(ms_list, 1), round(ms_linked, 1), round(ms_deque, 1)))

    return ket_qua
