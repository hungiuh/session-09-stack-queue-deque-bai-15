"""Hàng đợi phiếu trả hàng của Tiki."""

from collections import deque


class TwoStackQueue:
    # Hàng đợi phiếu trả hàng của Tiki, AI đề xuất cài bằng hai ngăn xếp (list):
    # _in nhận phiếu mới, _out để lấy phiếu ra.
    def __init__(self):
        self._in = []
        self._out = []

    def enqueue(self, ticket):
        self._in.append(ticket)

    def dequeue(self):
        if not self._out:
            while self._in:
                self._out.append(self._in.pop())
        if not self._out:
            raise IndexError("hàng đợi rỗng")
        return self._out.pop()

    def peek(self):
        if not self._out:
            while self._in:
                self._out.append(self._in.pop())
        if not self._out:
            raise IndexError("hàng đợi rỗng")
        return self._out[-1]

    def size(self):
        return len(self._in) + len(self._out)


class DequeQueue:
    """Hàng đợi phiếu trả hàng cài bằng collections.deque."""

    def __init__(self):
        self._tickets = deque()

    def enqueue(self, ticket):
        self._tickets.append(ticket)

    def dequeue(self):
        if not self._tickets:
            raise IndexError("hàng đợi rỗng")
        return self._tickets.popleft()

    def peek(self):
        if not self._tickets:
            raise IndexError("hàng đợi rỗng")
        return self._tickets[0]

    def size(self):
        return len(self._tickets)


if __name__ == "__main__":
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    q = TwoStackQueue()
    for t in ("TH01", "TH02", "TH03"):
        q.enqueue(t)
    print("Xử lý:", q.dequeue(), q.dequeue())
    print("Đầu hàng:", q.peek())
    print("Xử lý:", q.dequeue())
