from abc import ABC, abstractmethod

# Lớp trừu tượng Employee
class Employee(ABC):
    def __init__(self, employee_id, name):
        self.employee_id = employee_id
        self.name = name

    def display_info(self):
        # Hiển thị thông tin cơ bản
        print(f"Mã NV: {self.employee_id} | Họ tên: {self.name} | Loại: {self.__class__.__name__.replace('Employee','')}")

    @abstractmethod
    def calculate_salary(self):
        pass


# Nhân viên toàn thời gian
class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, base_salary, bonus):
        super().__init__(employee_id, name)
        self.base_salary = base_salary
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.bonus


# Nhân viên bán thời gian
class PartTimeEmployee(Employee):
    def __init__(self, employee_id, name, working_hours, hourly_rate):
        super().__init__(employee_id, name)
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.working_hours * self.hourly_rate


# Thực tập sinh
class InternEmployee(Employee):
    def __init__(self, employee_id, name, allowance):
        super().__init__(employee_id, name)
        self.allowance = allowance

    def calculate_salary(self):
        return self.allowance


# Mock data
employees = [
    FullTimeEmployee("E001", "Nguyen Van A", 15000000, 3000000),
    PartTimeEmployee("E002", "Tran Thi B", 80, 50000),
    InternEmployee("E003", "Le Van C", 3000000)
]


# Hiển thị danh sách nhân viên
def display_employees(employees):
    print("--- DANH SÁCH NHÂN VIÊN ---")
    for emp in employees:
        emp.display_info()


# Hiển thị bảng lương
def display_salaries(employees):
    print("--- BẢNG LƯƠNG NHÂN VIÊN ---")
    for emp in employees:
        salary = emp.calculate_salary()
        print(f"{emp.employee_id} | {emp.name} | Lương: {salary:,.0f} VND")


# Menu chương trình
def main():
    while True:
        print("\n=== EMPLOYEE SALARY MANAGER ===")
        print("1. Xem danh sách nhân viên")
        print("2. Tính lương toàn bộ nhân viên")
        print("3. Thoát chương trình")
        print("================================")
        choice = input("Chọn chức năng (1-3): ")

        if choice == "1":
            display_employees(employees)
        elif choice == "2":
            display_salaries(employees)
        elif choice == "3":
            print("Cảm ơn bạn đã sử dụng Employee Salary Manager!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng thử lại.")


if __name__ == "__main__":
    main()
