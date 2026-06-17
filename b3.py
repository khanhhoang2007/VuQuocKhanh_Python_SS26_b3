# (1) Phân tích và thiết kế giải pháp
# 1. Sơ đồ cấu trúc lớp
#                 Champion (ABC)
#                        │
#         ┌──────────────┴──────────────┐
#         │                             │
#      Warrior                       Mage

# Champion (Abstract Base Class)

# Thuộc tính chung:

# champion_id
# name
# base_hp
# base_atk

# Phương thức:

# calculate_skill_damage() (abstract method)
# get_combat_power()
# add()
# gt()

# Warrior

# Kế thừa Champion.

# Thuộc tính riêng:

# shield_bonus

# Ghi đè:

# calculate_skill_damage()

# Mage

# Kế thừa Champion.

# Thuộc tính riêng:

# ability_power

# Ghi đè:

# calculate_skill_damage()
# 2. Phân tích tính Đa hình (Polymorphism)

# Phương thức:

# calculate_skill_damage()

# được khai báo ở lớp cha:

# @abstractmethod
# def calculate_skill_damage(self):
#     pass

# Nhưng mỗi lớp con sẽ tự định nghĩa cách tính sát thương riêng.

# Ví dụ:

# class Warrior:
#     def calculate_skill_damage(self):
#         return self.base_atk * 2 + self.shield_bonus
# class Mage:
#     def calculate_skill_damage(self):
#         return self.base_atk * self.ability_power

# Khi sử dụng:

# for champion in champion_pool:
#     print(champion.calculate_skill_damage())

# Python sẽ tự gọi đúng phiên bản của từng lớp.

# Không cần:

# if isinstance(champion, Warrior):
#     ...
# elif isinstance(champion, Mage):
#     ...

# Đây chính là tính Đa hình.

# Lợi ích khi mở rộng hệ tướng

# Sau này nếu Studio bổ sung:

# Assassin
# Ranger
# Tank
# Support
# Necromancer

# chỉ cần:

# class Assassin(Champion):
#     def calculate_skill_damage(self):
#         ...

# Mọi chức năng cũ:

# get_combat_power()
# compare champion
# team power

# vẫn hoạt động mà không phải sửa code hệ thống.

# Đây là nguyên tắc:

# Open for Extension
# Closed for Modification

# trong OOP.

# 3. Phân tích Nạp chồng toán tử (add)

# Giả sử có:

# warrior = Warrior(...)
# mage = Mage(...)

# và:

# warrior.get_combat_power() = 1650
# mage.get_combat_power() = 1800

# Khi thực hiện:

# warrior + mage

# Python sẽ gọi:

# warrior.__add__(mage)

# Kết quả:

# 1650 + 1800 = 3450
# Tại sao phải hỗ trợ cộng với số nguyên hoặc số thực?

# Trong chức năng tính tổng đội hình:

# total_power = 0

# for champion in team:
#     total_power += champion

# Lần lặp đầu tiên:

# 0 + warrior

# Python sẽ cố thực hiện:

# warrior.__radd__(0)

# hoặc:

# warrior.__add__(0)

# Nếu không hỗ trợ kiểu số:

# int
# float

# sẽ phát sinh:

# TypeError

# Vì vậy trong __add__() cần xử lý 2 trường hợp:

# Trường hợp 1: Cộng với Champion
# warrior + mage
# return self.get_combat_power() + other.get_combat_power()
# Trường hợp 2: Cộng với số
# 1000 + warrior

# hoặc

# total += warrior
# return other + self.get_combat_power()

# Ví dụ:

# 0 + warrior
# 0 + 1650
# 1650

# Sau đó:

# 1650 + mage
# 1650 + 1800
# 3450

# Nhờ đó hệ thống có thể cộng dồn chiến lực toàn đội một cách tự nhiên bằng toán tử +.

# Kiến thức OOP được áp dụng
# Kiến thức	Ứng dụng
# Abstract Base Class (ABC)	Ngăn khởi tạo Champion trực tiếp
# Inheritance	Warrior và Mage kế thừa Champion
# super()	Tái sử dụng constructor lớp cha
# Polymorphism	calculate_skill_damage() có nhiều cách triển khai
# Operator Overloading	add(), gt()
# Encapsulation	Quản lý dữ liệu quân cờ theo từng đối tượng
# Open/Closed Principle	Thêm hệ tướng mới mà không sửa code cũ
