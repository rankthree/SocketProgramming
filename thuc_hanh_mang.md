# Thực Hành Mạng Máy Tính

---

## Phần 1: Công cụ mạng & Wireshark

### 1.1 Các lệnh công cụ mạng

#### `ipconfig` — Xem thông tin IP
```bash
ipconfig              # xem IP, subnet mask, gateway
ipconfig /all         # xem đầy đủ (MAC, DNS, DHCP...)
```

#### `ping` — Kiểm tra kết nối
```bash
ping google.com       # ping tên miền
ping 8.8.8.8          # ping địa chỉ IP
ping -n 10 google.com # ping 10 lần
```
**Ghi nhận:** thời gian phản hồi (ms), số gói mất.

#### `netstat` — Xem kết nối mạng hiện tại
```bash
netstat -an           # xem tất cả kết nối + cổng
netstat -b            # xem ứng dụng đang dùng kết nối (cần quyền Admin)
netstat -r            # xem bảng định tuyến (routing table)
```

#### `tracert` — Theo dõi đường đi gói tin
```bash
tracert google.com    # xem các hop từ máy bạn tới google
tracert 8.8.8.8
```
**Ghi nhận:** số hop, địa chỉ IP từng hop, thời gian trễ.

#### `nslookup` — Tra cứu DNS
```bash
nslookup google.com           # tìm IP từ tên miền
nslookup google.com 8.8.8.8   # dùng DNS server cụ thể
nslookup -type=MX gmail.com   # xem mail server
```

---

### 1.2 Phân tích gói tin với Wireshark

**Bước 1:** Tải và cài Wireshark tại https://www.wireshark.org

**Bước 2:** Mở Wireshark → chọn interface mạng đang dùng (Wi-Fi hoặc Ethernet) → nhấn **Start**

**Bước 3:** Sinh traffic để bắt gói — mở terminal và chạy:
```bash
ping google.com
```

**Bước 4:** Dừng bắt gói (nhấn nút Stop màu đỏ)

**Bước 5:** Lọc gói tin theo giao thức:
```
icmp          # lọc gói ping
dns           # lọc truy vấn DNS
http          # lọc HTTP
tcp           # lọc TCP
udp           # lọc UDP
```

**Bước 6:** Phân tích một gói tin — nhấn vào gói bất kỳ, quan sát 3 vùng:
- **Packet list** (trên): danh sách gói
- **Packet details** (giữa): các tầng giao thức (Ethernet, IP, TCP/UDP, ứng dụng)
- **Packet bytes** (dưới): dữ liệu thô dạng hex

**Ghi nhận kết quả:**
- IP nguồn, IP đích
- Giao thức sử dụng
- Thời gian và kích thước gói

---

## Phần 2: Cài đặt và thử nghiệm FTP

### 2.1 Cài đặt FTP Server — Quick'n Easy FTP Server

**Bước 1:** Tải phần mềm tại:
> https://www.pablosoftwaresolutions.com/html/quick_n_easy_ftp_server.html

**Bước 2:** Cài đặt và mở chương trình

**Bước 3:** Tạo tài khoản người dùng
- Vào **Users** → **Add User**
- Điền: Username, Password
- Chọn thư mục chia sẻ (Home Directory)
- Cấp quyền: Read / Write / Delete theo nhu cầu

**Bước 4:** Khởi động server
- Nhấn **Start Server**
- Server mặc định lắng nghe trên cổng **21**
- Ghi lại địa chỉ IP máy server bằng lệnh:
```bash
ipconfig
```

---

### 2.2 Kết nối FTP bằng FileZilla Client

**Bước 1:** Tải FileZilla Client tại https://filezilla-project.org

**Bước 2:** Mở FileZilla → điền thông tin kết nối:
```
Host:     <IP của máy server>
Username: <tên tài khoản đã tạo>
Password: <mật khẩu>
Port:     21
```
Nhấn **Quickconnect**

**Bước 3:** Truyền file
- Panel trái: thư mục máy local
- Panel phải: thư mục máy server
- Kéo thả file từ trái sang phải để **upload**
- Kéo thả file từ phải sang trái để **download**

**Bước 4:** Ghi nhận kết quả
- Tốc độ truyền (KB/s)
- Log kết nối ở phía dưới FileZilla
- Dùng Wireshark lọc `ftp` để xem gói tin FTP (có thể thấy username/password dạng plaintext vì FTP không mã hóa)

---

## Phần 3: Cài đặt và thử nghiệm DNS

### 3.1 Cài đặt DNS Server — SimpleDNS

**Bước 1:** Tải SimpleDNS Plus tại:
> https://simpledns.plus (có bản dùng thử miễn phí)

**Bước 2:** Cài đặt và mở chương trình

---

### 3.2 Cấu hình tên miền cục bộ

**Bước 1:** Tạo zone mới
- Vào **Records** → **New Zone**
- Điền tên miền cục bộ, ví dụ: `test.local`
- Chọn loại: **Primary Zone**

**Bước 2:** Thêm bản ghi A (trỏ tên miền về IP)
- Nhấn **Add Record** → chọn loại **A**
- Name: `www`
- IP Address: `127.0.0.1` (hoặc IP máy server)
- Kết quả: `www.test.local` → `127.0.0.1`

**Bước 3:** Khởi động DNS server
- Nhấn **Start Server**
- Server lắng nghe trên cổng **53** (UDP)

---

### 3.3 Cấu hình máy client dùng DNS server vừa tạo

**Bước 1:** Vào **Control Panel** → **Network and Sharing Center** → **Change adapter settings**

**Bước 2:** Chuột phải vào card mạng → **Properties** → **IPv4** → **Properties**

**Bước 3:** Chọn **Use the following DNS server addresses**:
```
Preferred DNS server: 127.0.0.1   (nếu test trên cùng máy)
                hoặc: <IP máy chạy SimpleDNS>
```

---

### 3.4 Thử nghiệm và phân tích

**Thử nghiệm bằng nslookup:**
```bash
nslookup www.test.local
nslookup www.test.local 127.0.0.1
```
**Kết quả mong đợi:** trả về IP `127.0.0.1`

**Thử nghiệm bằng ping:**
```bash
ping www.test.local
```

**Thử nghiệm bằng trình duyệt:**
```
http://www.test.local
```

**Phân tích bằng Wireshark:**
- Lọc: `dns`
- Quan sát gói **DNS Query** (máy hỏi) và **DNS Response** (server trả lời)
- Ghi nhận: tên miền truy vấn, IP trả về, thời gian phản hồi

---

## Bảng tổng kết

| Phần | Công cụ | Cổng/Giao thức | Mục đích |
|------|---------|---------------|---------|
| 1 | ping, ipconfig, netstat, tracert, nslookup | ICMP, UDP | Kiểm tra mạng |
| 1 | Wireshark | Tất cả | Bắt & phân tích gói tin |
| 2 | Quick'n Easy FTP Server + FileZilla | TCP cổng 21 | Truyền file |
| 3 | SimpleDNS | UDP cổng 53 | Phân giải tên miền |
