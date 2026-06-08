# Biến toàn cục
atm_vault_balance = 50000000
user_account_balance = 10000000

def menu():
    print("\n============= SMART ATM =============")
    print("1. Xem số dư")
    print("2. Nạp tiền")
    print("3. Rút tiền")
    print("4. Kết thúc giao dịch")
    print("=====================================")

def display_balances():
    print("\n--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")

def deposit_money(amount):
    """
    Cập nhật số dư tài khoản và tiền mặt ATM khi nạp tiền.
    :param amount: Số tiền nạp vào
    :return: True nếu thành công
    """
    global atm_vault_balance, user_account_balance
    atm_vault_balance += amount
    user_account_balance += amount
    print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.")
    return True

def check_withdrawal_rules(amount):
    """
    Kiểm tra các quy tắc trước khi rút tiền.
    :param amount: Số tiền muốn rút
    :return: Trạng thái lỗi hoặc 'OK'
    """
    fee = 1100
    total_deduction = amount + fee
    
    if amount <= 0:
        return "INVALID_AMOUNT"
    if amount % 50000 != 0:
        return "NOT_MULTIPLE"
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    
    return "OK"

def execute_withdrawal(total_deduction, amount_to_dispense):
    """
    Thực hiện trừ tiền khỏi tài khoản và kho tiền ATM.
    :param total_deduction: Tổng tiền trừ tài khoản (tiền rút + phí)
    :param amount_to_dispense: Số tiền khách nhận được
    """
    global atm_vault_balance, user_account_balance
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense
    print(f"Phí giao dịch: 1,100 VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")

def main():
    while True:
        menu()
        choice = input("Vui lòng chọn giao dịch (1-4): ")
        match choice:
            case '1':
                display_balances()
            
            case '2':
                while True:
                    try:
                        amount = int(input("Nhập số tiền muốn nạp: "))
                        if amount <= 0:
                            print("Số tiền không hợp lệ")
                        else:
                            deposit_money(amount)
                            break
                    except ValueError:
                        print("Vui lòng nhập số hợp lệ.")
                    
            case '3':
                while True:
                    try:
                        amount = int(input("Nhập số tiền cần rút: "))
                        status = check_withdrawal_rules(amount)
                        
                        if status == "OK":
                            print("Giao dịch đang xử lý...")
                            execute_withdrawal(amount + 1100, amount)
                            break
                        elif status == "INVALID_AMOUNT":
                            print("Số tiền không hợp lệ")
                        elif status == "NOT_MULTIPLE":
                            print("Số tiền rút phải là bội số của 50,000")
                        elif status == "ATM_OUT_OF_CASH":
                            print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
                        elif status == "INSUFFICIENT_FUNDS":
                            print("Giao dịch thất bại: Số dư tài khoản không đủ.")
                    except ValueError:
                        print("Vui lòng nhập số hợp lệ.")
                    
            case '4':
                print("Cảm ơn quý khách đã sử dụng dịch vụ!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn lại.")

main()