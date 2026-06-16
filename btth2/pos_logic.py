import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}


class ItemNotFoundError(Exception):
    """
    Raised when drink code does not exist.
    """


class InvalidQuantityError(Exception):
    """
    Raised when quantity <= 0.
    """


def view_menu():
    """
    Display drink menu.
    """
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")

    for code, drink in DRINK_MENU.items():
        print(
            f"[{code}] - {drink['name']} - "
            f"{drink['price']:,} VNĐ"
        )


def add_to_order(current_order, drink_code, quantity):
    """
    Add drink into current order.

    Args:
        current_order (list): Shopping cart.
        drink_code (str): Drink code.
        quantity (int): Quantity.

    Raises:
        ItemNotFoundError
        InvalidQuantityError
    """

    drink_code = drink_code.strip().upper()

    if drink_code not in DRINK_MENU:
        raise ItemNotFoundError

    if quantity <= 0:
        raise InvalidQuantityError

    current_order.append(
        {
            "code": drink_code,
            "quantity": quantity
        }
    )

    logging.info(
        "Added %s of %s to order",
        quantity,
        drink_code
    )


def calculate_total(current_order):
    """
    Calculate total order amount.

    Returns:
        int: total amount.
    """

    total = 0

    for item in current_order:
        price = DRINK_MENU[item["code"]]["price"]

        total += price * item["quantity"]

    return total


def view_order(current_order):
    """
    Display current order.
    """

    if not current_order:
        print(
            "\nGiỏ hàng trống, "
            "vui lòng chọn món (Chức năng 2)."
        )
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    print(
        "Mã SP | Tên đồ uống          | "
        "Đơn giá  | Số lượng | Thành tiền"
    )

    print("-" * 64)

    for item in current_order:
        code = item["code"]

        name = DRINK_MENU[code]["name"]

        price = DRINK_MENU[code]["price"]

        quantity = item["quantity"]

        amount = price * quantity

        print(
            f"{code:<5} | "
            f"{name:<20} | "
            f"{price:>8,} | "
            f"{quantity:^8} | "
            f"{amount:>10,} VNĐ"
        )

    print("-" * 64)

    print(
        f"Tổng tiền cần thanh toán: "
        f"{calculate_total(current_order):,} VNĐ"
    )


def checkout(current_order):
    """
    Checkout current order.
    """

    if not current_order:
        print(
            "Giỏ hàng trống, "
            "vui lòng chọn món (Chức năng 2)."
        )
        return

    total = calculate_total(current_order)

    print("\n--- THANH TOÁN ---")
    print(
        f"Tổng tiền cần thanh toán: "
        f"{total:,} VNĐ"
    )

    choice = input(
        f"Xác nhận thanh toán "
        f"{total:,} VNĐ? (y/n): "
    ).lower()

    if choice == "y":
        current_order.clear()

        logging.info("Checkout successful")

        print("Thanh toán thành công.")
        print("Giỏ hàng đã được làm trống.")

    elif choice == "n":
        print(
            "Đã hủy thao tác thanh toán. "
            "Quay lại menu chính."
        )

    else:
        print(
            "Lựa chọn không hợp lệ. "
            "Thanh toán đã bị hủy."
        )
