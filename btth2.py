saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]
while True:
    choice = input('''
===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình
> Nhập lựa chọn: ''')
    if choice == '1':
        if len(saving_accounts) == 0:
            print('Danh sách sổ tiết kiệm hiện đang trống')
        else:
            print('Danh sách sổ tiết kiệm:')
            for i, acc in enumerate(saving_accounts):
                print(f'{i}. Mã số: {acc['account_id']} | Khách hàng: {acc['customer_name']} | Số tiền gửi: {acc['balance']} | Kỳ hạn: {acc['term_months']} | Lãi suất: {acc['interest_rate']} | Trạng thái: {acc['status']}')
    elif choice == '2':
        while True:
            new_id = input('Nhập mã sổ tiết kiệm: ').replace(' ', '').upper()
            for acc in saving_accounts:
                if new_id == acc['account_id']:
                    print('Mã sổ tiết kiệm đã tồn tại!')
                    continue
            break
        while True:
            new_cus_name = input('Nhập tên khách hàng:').strip()
            if new_cus_name == '':
                print('Tên khách hàng không được để trống')
            else:
                break
        while True:
            new_balance = int(input('Nhập số tiền gửi: '))
            new_term_months = int(input('Nhập kỳ hạn gửi theo tháng: '))
            if new_balance <= 0 or new_term_months <= 0:
                print('Số tiền gửi hoặc kỳ hạn không hợp lệ')
            else:
                break
        while True:
            new_inter_rate = float(input('Nhập lãi suất năm: '))
            if new_inter_rate > 0:
                break
            else:
                print('Lãi suất không hợp lệ!')
        saving_accounts.append({
            "account_id": new_id,
            "customer_name": new_cus_name,
            "balance": new_balance,
            "term_months": new_term_months,
            "interest_rate": new_inter_rate,
            "status": "active"
        })
    elif choice == '3':
        check = False
        find_id = input('Nhập mã sổ tiết kiệm: ').replace(' ', '').upper()
        for i, acc in enumerate(saving_accounts):
            if acc['account_id'] == find_id:
                find_index = i
                check = True
                break
        if not(check):
            print('Không tìm thấy mã sổ tiết kiệm')
        elif saving_accounts[find_index]['status'] != 'active':
            print('Không thể cập nhật sổ tiết kiệm đã tất toán')
        else:
            while True:
                new_cus_name = input('Nhập tên khách hàng:').strip()
                if new_cus_name == '':
                    print('Tên khách hàng không được để trống')
                else:
                    break
            while True:
                new_balance = int(input('Nhập số tiền gửi: '))
                new_term_months = int(input('Nhập kỳ hạn gửi theo tháng: '))
                if new_balance <= 0 or new_term_months <= 0:
                    print('Số tiền gửi hoặc kỳ hạn không hợp lệ')
                else:
                    break
            while True:
                new_inter_rate = float(input('Nhập lãi suất năm: '))
                if new_inter_rate > 0:
                    break
                else:
                    print('Lãi suất không hợp lệ!')
            saving_accounts[find_index] = {
                "account_id": find_id,
                "customer_name": new_cus_name,
                "balance": new_balance,
                "term_months": new_term_months,
                "interest_rate": new_inter_rate,
                "status": "active"
            }
    elif choice == '4':
        check = False
        find_id = input('Nhập mã sổ tiết kiệm cần tất toán/xóa: ').replace(' ', '').upper()
        for i, acc in enumerate(saving_accounts):
            if acc['account_id'] == find_id:
                find_index = i
                check = True
                break
        if not(check):
            print('Không tìm thấy mã sổ tiết kiệm')
        else:
            saving_accounts[find_index]['status'] = 'closed'
    elif choice == '5':
        check = False
        find_id = input('Nhập mã sổ tiết kiệm cần tính lãi: ').replace(' ', '').upper()
        for i, acc in enumerate(saving_accounts):
            if acc['account_id'] == find_id:
                find_index = i
                check = True
                break
        if not(check):
            print('Không tìm thấy mã sổ tiết kiệm')
        elif saving_accounts[find_index]['status'] != 'active':
            print('Không thể tính lãi sổ tiết kiệm đã tất toán')
        else:
            interest = saving_accounts[find_index]['balance'] * saving_accounts[find_index]['interest_rate'] / 100 * saving_accounts[find_index]['term_months'] / 12
            print(f'Tiền lãi dự kiến: {interest}')
            print(f'Tổng tiền nhận khi đến hạn: {saving_accounts[find_index]['balance'] + interest}')
    elif choice == '6':
        check = False
        find_id = input('Nhập mã sổ tiết kiệm cần kiểm tra: ').replace(' ', '').upper()
        for i, acc in enumerate(saving_accounts):
            if acc['account_id'] == find_id:
                find_index = i
                check = True
                break
        while True:
            real_month = input('Nhập số tháng thực gửi: ')
            if not(real_month.isdigit()):
                print('Số tháng thực gửi không hợp lệ')
            if int(real_month) <= 0 or int(real_month) > saving_accounts[find_index]['term_months']:
                print('Số tháng thực gửi không hợp lệ')
            else:
                real_month = int(real_month)
                break
        if not(check):
            print('Không tìm thấy mã sổ tiết kiệm')
        elif saving_accounts[find_index]['status'] != 'active':
            print('Không thể rút tiền trước hạn sổ tiết kiệm đã tất toán')
        else:
            if real_month < saving_accounts[find_index]['term_months']:
                saving_accounts[find_index]['interest_rate'] = 0.5
            print(f'Tổng tiền nhận khi đến hạn: {saving_accounts[find_index]['balance'] + (saving_accounts[find_index]['balance'] * saving_accounts[find_index]['interest_rate'] / 100 * saving_accounts[find_index]['term_months'] / 12)}')
    elif choice == '7':
        print('Thoát chương trình')
        break
    else:
        print('Lựa chọn không hợp lệ, vui lòng nhập lại')