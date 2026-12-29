students = [
    {"id":"sv01","full_name":"Nguyễn Văn Nam","address":"xã Thanh Oai - TP Hà Nội"},
    {"id":"sv02","full_name":"Ngô Văn Công","address":"xã Thanh Oai - TP Hà Nội"},
    {"id":"sv03","full_name":"Trần Khánh Huyền","address":"xã Nho Quan - tỉnh Ninh Bình"},
    {"id":"sv04","full_name":"Trương Văn Bình","address":"xã Nho Quan - tỉnh Ninh Bình"},
    {"id":"sv05","full_name":"Nguyễn Thanh Hương","address":"xã Vĩnh Bảo - TP Hải Phòng"}
]

# address = "xã Thanh Oai - TP Hà Nội"

# print(address.split("-")[0].strip().replace("xã ",""))

# address1 = "xã Nho Quan - tỉnh Ninh Bình"

# province = " ".join(address1.split("-")[1].strip().split()[1:]).strip()
# print(province)

students.sort(key=lambda st : st["address"].split("-")[0].strip().replace("xã ",""))
#Tìm theo xã:
def binary_search_by_village(a, village, low, hight):
    if low <= hight:
        mid = (low + hight) // 2
        village = village.strip().lower()

        village_compare = a[mid]["address"].split("-")[0].strip().replace("xã ","").lower()

        if village == village_compare:
            left = right = mid
            while left>0 and a[left-1]["address"].split("-")[0].strip().replace("xã ","").lower()==village:
                left -= 1
            while right<len(a)-1 and a[right+1]["address"].split("-")[0].strip().replace("xã ","").lower()==village:
                right += 1
            return a[left:right+1]
        elif village>village_compare:
            return binary_search_by_village(a,village,mid+1,hight)
        else:
            return binary_search_by_village(a,village,low,mid-1)
    return []

village = input("Nhập tên xã cần tìm: ")
result = binary_search_by_village(students,village,0,len(students)-1)

if result:
    print(f"Tìm thấy các sinh viên ở xã {village}:")
    for s in result:
        print(f"{s["id"]} - {s["full_name"]} - {s["address"]}")
else:
    print(f"Không tìm thấy sinh viên nào ở xã {village}")