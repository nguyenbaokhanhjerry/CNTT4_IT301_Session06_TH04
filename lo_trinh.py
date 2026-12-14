"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi. Điểm dừng đánh số từ 1 khi giao tiếp với tài xế.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch, không dùng insert, pop(i), reverse, [::-1], reversed.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    return [
        "Kho Quận 1",
        "Chợ Bến Thành",
        "Nhà thờ Đức Bà",
        "Landmark 81",
        "Thảo Điền"
    ]


def check_name(name):
    name = name.strip()
    if len(name) < 1 or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    n = len(route)

    if pos < 1 or pos > n + 1:
        raise ValueError(f"Vị trí phải từ 1 đến {n + 1}")

    name = check_name(name)

    for i in range(n, pos - 1, -1):
        if i < n + 1:
            if i == n:
                route.append(route[i - 1])
            else:
                route[i] = route[i - 1]

    route[pos - 1] = name
    return n - pos + 1


def remove_stop(route, pos):
    n = len(route)

    if n == 0:
        raise ValueError("Vị trí phải từ 1 đến 0")

    if pos < 1 or pos > n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")

    name = route[pos - 1]

    for i in range(pos - 1, n - 1):
        route[i] = route[i + 1]

    route.pop()
    return name, n - pos


def reverse_range(route, left, right):
    swaps = 0

    while left < right:
        temp = route[left]
        route[left] = route[right]
        route[right] = temp

        left += 1
        right -= 1
        swaps += 1

    return swaps


def reverse_route(route):
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    n = len(route)

    if k < 1 or k > n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")

    if k == 1:
        return 0

    swaps = 0

    swaps += reverse_range(route, 0, k - 2)
    swaps += reverse_range(route, k - 1, n - 1)
    swaps += reverse_range(route, 0, n - 1)

    return swaps
