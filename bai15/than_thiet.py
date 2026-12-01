
"""Báo cáo khách hàng thân thiết của gian hàng Shopee."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    normalized = [b.strip().upper() for b in buyers]
    result = []

    for b in normalized:
        if normalized.count(b) >= min_orders and b not in result:
            result.append(b)

    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp tối ưu: sắp xếp mã khách rồi đếm các mã liên tiếp."""
    normalized = [b.strip().upper() for b in buyers]
    normalized.sort()

    result = []
    i = 0

    while i < len(normalized):
        j = i + 1

        while j < len(normalized) and normalized[j] == normalized[i]:
            j += 1

        if j - i >= min_orders:
            result.append(normalized[i])

        i = j

    return result


if __name__ == "__main__":
    buyers = ["KH01", "KH02", "KH01", "KH03", "KH01"]
    min_orders = 2

    print("Danh sách đơn:", buyers)
    print(f"Khách có từ {min_orders} đơn:", loyal_customers(buyers, min_orders))
    print(f"Kết quả tối ưu:", loyal_customers_fast(buyers, min_orders))
