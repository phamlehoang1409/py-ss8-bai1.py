# Giair Phasp
# Chương trình sử dụng vòng lặp while True để hiển thị menu và cho phép người dùng chọn chức năng từ 1 đến 5


import re

video_description = ""
hashtag_list = []

while True:
    print("\n=MENU ")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên tài khoản TikTok")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue

    if choice == 1:
        account_name = input("Nhập tên tài khoản: ").strip()

        if account_name == "":
            print("Tên tài khoản không được rỗng")
            continue

        video_title = input("Nhập tiêu đề video: ").strip()

        video_description = input("Nhập mô tả video: ").strip()

        if video_description == "":
            print("Mô tả video không được rỗng")
            continue

        hashtags_input = input(
            "Nhập danh sách hashtag (cách nhau dấu phẩy): "
        )

        hashtag_list = []

        for tag in hashtags_input.split(","):
            tag = tag.strip()

            if tag != "":
                hashtag_list.append(tag)

        print("\n===== BÁO CÁO THỐNG KÊ =====")

        print("Tên tài khoản:",
              account_name.strip())

        print("Tiêu đề video:",
              video_title.strip().title())

        print("Mô tả video:",
              video_description.strip())

        print("Độ dài mô tả:",
              len(video_description.strip()))

        print("Số lượng từ:",
              len(video_description.split()))

        print("Danh sách hashtag:",
              hashtag_list)

        print("Số lượng hashtag:",
              len(hashtag_list))

        print("Mô tả chữ thường:",
              video_description.lower())

        print("Mô tả chữ hoa:",
              video_description.upper())
    elif choice == 2:
        account_input = input(
            "Nhập tên tài khoản TikTok: "
        ).strip()

        if account_input == "":
            print("Tên tài khoản không được rỗng")
            continue

        normalized_account = account_input.lower()

        if not normalized_account.startswith("@"):
            normalized_account = "@" + normalized_account

        print("\nTên tài khoản ban đầu:",
              account_input)

        print("Tên tài khoản chuẩn hóa:",
              normalized_account)

    elif choice == 3:
        hashtag = input(
            "Nhập hashtag cần kiểm tra: "
        ).strip()

        if hashtag == "":
            print("Hashtag không được rỗng")

        elif not hashtag.startswith("#"):
            print("Hashtag phải bắt đầu bằng ký tự #")

        elif len(hashtag) < 2:
            print("Hashtag phải có ít nhất 2 ký tự")

        elif " " in hashtag:
            print("Hashtag không được chứa khoảng trắng")

        elif not re.match(r"^#[A-Za-z0-9_]+$",
                          hashtag):
            print(
                "Hashtag chỉ được chứa chữ cái, số hoặc dấu gạch dưới"
            )

        else:
            print("Hashtag hợp lệ")

            hashtag_list.append(hashtag)

            print("Đã thêm hashtag vào danh sách")

            print("Danh sách hashtag hiện tại:")
            print(hashtag_list)

    elif choice == 4:
        if video_description.strip() == "":
            print("Chưa có mô tả video")
            continue

        keyword = input(
            "Nhập từ khóa cần tìm: "
        ).strip()

        replacement = input(
            "Nhập từ khóa thay thế: "
        ).strip()

        if keyword in video_description:
            count_keyword = video_description.count(
                keyword
            )

            video_description = (
                video_description.replace(
                    keyword,
                    replacement
                )
            )

            print("\nMô tả sau khi thay thế:")
            print(video_description)

            print("Số lần xuất hiện:",
                  count_keyword)

        else:
            print(
                "Không tìm thấy từ khóa trong mô tả"
            )
    elif choice == 5:
        print("Thoát chương trình")
        break