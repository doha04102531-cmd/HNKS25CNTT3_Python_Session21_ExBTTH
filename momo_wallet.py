import logging
import os


logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class InvalidAmountError(Exception):
    """Lỗi số tiền không hợp lệ."""


class InsufficientBalanceError(Exception):
    """Lỗi số dư không đủ."""


class Wallet:
    """Ví MoMo giả lập."""

    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        if amount <= 0:
            logging.error(
                f"InvalidAmountError: "
                f"Attempted to process {amount} VND."
            )
            raise InvalidAmountError

        self.balance += amount

        logging.info(
            f"Deposit successful: +{amount} VND. "
            f"Current Balance: {self.balance}"
        )

    def transfer(self, phone, amount):
        if amount <= 0:
            logging.error(
                f"InvalidAmountError: "
                f"Attempted to process {amount} VND."
            )
            raise InvalidAmountError

        if amount > self.balance:
            logging.error(
                f"InsufficientBalanceError: "
                f"Attempted to transfer {amount} VND "
                f"with balance {self.balance} VND."
            )
            raise InsufficientBalanceError

        if amount >= 10000000:
            logging.warning(
                f"High value transaction detected: "
                f"{amount} VND to {phone}"
            )

        self.balance -= amount

        logging.info(
            f"Transfer successful: -{amount} VND "
            f"to {phone}. "
            f"Current Balance: {self.balance}"
        )

    def get_balance(self):
        logging.info(
            f"Balance checked. "
            f"Current Balance: {self.balance}"
        )
        return self.balance


def display_menu():
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem lịch sử hệ thống")
    print("4. Xem số dư tài khoản")
    print("5. Thoát chương trình")
    print("====================================")


def deposit_money(wallet):
    print("\n--- NẠP TIỀN VÀO VÍ ---")

    while True:
        try:
            amount = int(
                input("Nhập số tiền cần nạp: ")
            )

            wallet.deposit(amount)

            print(
                f"Nạp tiền thành công: "
                f"+{amount:,} VND"
            )

            print(
                f"Số dư hiện tại: "
                f"{wallet.balance:,} VND"
            )
            break

        except ValueError:
            logging.error(
                "ValueError: "
                "Invalid numeric input for deposit."
            )
            print(
                "Lỗi: Vui lòng nhập số tiền hợp lệ."
            )

        except InvalidAmountError:
            print(
                "Lỗi: Số tiền giao dịch "
                "phải lớn hơn 0."
            )


def transfer_money(wallet):
    print("\n--- CHUYỂN TIỀN ---")

    phone = input(
        "Nhập số điện thoại người nhận: "
    )

    if not (
        phone.isdigit() and len(phone) == 10
    ):
        print("Số điện thoại không hợp lệ.")
        return

    try:
        amount = int(
            input("Nhập số tiền cần chuyển: ")
        )

        wallet.transfer(phone, amount)

        print(
            f"\nChuyển tiền thành công tới "
            f"số điện thoại {phone}"
        )

        print(
            f"Số tiền đã chuyển: "
            f"{amount:,} VND"
        )

        print(
            f"Số dư còn lại: "
            f"{wallet.balance:,} VND"
        )

    except ValueError:
        logging.error(
            "ValueError: "
            "Invalid numeric input for transfer."
        )
        print(
            "Lỗi: Vui lòng nhập số tiền hợp lệ."
        )

    except InvalidAmountError:
        print(
            "Lỗi: Số tiền giao dịch "
            "phải lớn hơn 0."
        )

    except InsufficientBalanceError:
        print(
            "\nGiao dịch thất bại: "
            "Số dư của bạn không đủ."
        )

        print(
            f"Số dư hiện tại: "
            f"{wallet.balance:,} VND"
        )


def show_logs():
    print(
        "\n--- 5 SỰ KIỆN GẦN NHẤT "
        "TRONG HỆ THỐNG ---"
    )

    if not os.path.exists(
        "momo_transactions.log"
    ):
        print(
            "Chưa có lịch sử giao dịch nào."
        )
        return

    with open(
        "momo_transactions.log",
        "r",
        encoding="utf-8"
    ) as file:
        logs = file.readlines()

    if len(logs) == 0:
        print(
            "Chưa có lịch sử giao dịch nào."
        )
        return

    for index, log in enumerate(
        logs[-5:],
        start=1
    ):
        print(f"{index}. {log.strip()}")


def show_balance(wallet):
    print("\n--- SỐ DƯ VÍ MOMO ---")

    balance = wallet.get_balance()

    print(
        f"Số dư hiện tại: "
        f"{balance:,} VND"
    )


def main():
    wallet = Wallet()

    while True:
        display_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        )

        if choice == "1":
            deposit_money(wallet)

        elif choice == "2":
            transfer_money(wallet)

        elif choice == "3":
            show_logs()

        elif choice == "4":
            show_balance(wallet)

        elif choice == "5":
            logging.info("System shutdown")

            print(
                "\nCảm ơn bạn đã sử dụng dịch vụ."
            )
            break

        else:
            print(
                "Vui lòng chọn từ 1 đến 5."
            )


main()