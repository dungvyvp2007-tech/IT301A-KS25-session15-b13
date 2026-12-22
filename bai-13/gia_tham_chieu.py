"""Giá tham chiếu: giá thấp thứ k trong một danh mục của Lazada."""


def kth_cheapest_v1(prices, k):
    """Giải pháp 1: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices."""
    # Sắp xếp nổi bọt toàn bộ bản sao. Thời gian O(n²), bộ nhớ O(n).
    if not 1 <= k <= len(prices):
        return None
    data = prices.copy()
    for end in range(len(data) - 1, 0, -1):
        for i in range(end):
            if data[i] > data[i + 1]:
                data[i], data[i + 1] = data[i + 1], data[i]
    return data[k - 1]


def kth_cheapest_v2(prices, k):
    """Giải pháp 2: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices."""
    # Chọn lần lượt k giá thấp nhất. Thời gian O(nk), bộ nhớ O(n).
    if not 1 <= k <= len(prices):
        return None
    data = prices.copy()
    for i in range(k):
        lowest = i
        for j in range(i + 1, len(data)):
            if data[j] < data[lowest]:
                lowest = j
        data[i], data[lowest] = data[lowest], data[i]
    return data[k - 1]


def reference_line(prices, k):
    """Dòng hiển thị giá tham chiếu, dùng giải pháp đã chọn; kiểm tra dữ liệu trước."""
    # Kiểm tra danh mục trước k, sau đó dùng v2. O(nk) thời gian, O(n) bộ nhớ.
    if not prices:
        return "Không có sản phẩm"
    if not 1 <= k <= len(prices):
        return f"k phải từ 1 đến {len(prices)}"
    price = kth_cheapest_v2(prices, k)
    return f"Giá thấp thứ {k}: {price} nghìn"


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    for k in (1, 2, 3, 9):
        print(reference_line(prices, k), "|", kth_cheapest_v1(prices, k), kth_cheapest_v2(prices, k))
    print(reference_line(prices, 0))
    print(reference_line(prices, 10))
    print(reference_line([], 1))
    print("List gốc:", prices)
