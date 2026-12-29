employees = [
    {"id":"nv01","full_name":"Nguyễn Thành An","department":"Kế toán"},
    {"id":"nv02","full_name":"Lê Văn An","department":"Kế toán"},
    {"id":"nv03","full_name":"Nguyễn Đức An","department":"Tổng hợp"},
    {"id":"nv04","full_name":"Nguyễn Văn Đông","department":"Nhân sự"},
    {"id":"nv05","full_name":"Ngô Việt Đông","department":"Marketing"},
    {"id":"nv06","full_name":"Nguyễn Trung Thành","department":"Kế toán"},
]
# Sắp xếp theo tên
employees.sort(key=lambda nv : nv["full_name"].split()[-1])

# Cài đặt tìm kiếm nhị phân để tìm theo tên:
def binary_search_by_name(a, name, low, hight):
    if low <= hight:
        mid = (low + hight) // 2
        name = name.strip().lower()

        if name in a[mid]["full_name"].strip().lower():
            left = right = mid
            while left>0 and name in a[left-1]["full_name"].strip().lower():
                left -= 1
            while right<len(a)-1 and name in a[right+1]["full_name"].strip().lower():
                right += 1
            return a[left:right+1]
        elif name > a[mid]["full_name"].split()[-1].strip().lower():
            return binary_search_by_name(a,name,mid+1,hight)
        else:
            return binary_search_by_name(a,name,low,mid-1)
    return []

name = input("Nhập vào tên cần tìm: ")
result = binary_search_by_name(employees,name,0,len(employees)-1)

if result:
    print("Tìm thấy nhân viên: ")
    for e in result:
        print(f"{e["id"]} - {e["full_name"]} - {e["department"]}")
else:
    print("Không tìm thấy nhân viên nào.")