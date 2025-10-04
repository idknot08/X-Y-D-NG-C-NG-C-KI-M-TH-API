### **Đoạn code này sử dụng **Locust** — một công cụ kiểm thử hiệu năng (load testing tool) — để kiểm tra khả năng xử lý của một API (ở đây là một API giả lập cửa hàng tạp hóa).**

### 1. **Import và thiết lập lớp kiểm thử**
```python
from locust import HttpUser, task, between
```
- `HttpUser`: lớp cha để định nghĩa một user mô phỏng thực hiện các request HTTP.
- `task`: decorator để đánh dấu một hàm là một task mà Locust sẽ thực thi.
- `between`: dùng để định nghĩa thời gian chờ giữa các lần gửi request (giả lập thời gian nghỉ của người dùng).

---

### 2. **Định nghĩa lớp kiểm thử**
```python
class GroceryStoreAPITest(HttpUser):
    wait_time = between(1, 3)
```
- Lớp `GroceryStoreAPITest` kế thừa `HttpUser`, đại diện cho một người dùng mô phỏng.
- `wait_time = between(1, 3)`: mỗi người dùng sẽ đợi từ 1 đến 3 giây giữa các request.

---

### 3. **Các task mô phỏng hành vi người dùng**
#### a. Lấy danh sách tất cả sản phẩm:
```python
@task(2)
def get_all_products(self):
    self.client.get("/products")
```
- `@task(2)`: task này có trọng số 2 (nhiều khả năng được gọi hơn các task có trọng số thấp).
- Gửi GET request đến `/products` để lấy danh sách sản phẩm.

---

#### b. Lấy thông tin 1 sản phẩm cụ thể:
```python
@task(2)
def get_single_product(self):
    self.client.get("/products/4643")
```
- GET `/products/4643`: Lấy thông tin sản phẩm có ID là 4643.

---

#### c. Tạo giỏ hàng mới:
```python
@task(1)
def add_new_cart(self):
    self.client.post("/carts")
```
- POST `/carts`: Gửi yêu cầu tạo mới một giỏ hàng trống.

---

#### d. Lấy thông tin giỏ hàng có sẵn:
```python
@task(1)
def get_cart_items(self):
    self.client.get("/carts/12345/items")
```
- GET `/carts/12345/items`: Giả lập người dùng kiểm tra các món hàng trong giỏ có ID là 12345 (ID này có thể là ví dụ).

---

### 4. **Chạy kiểm thử với Locust**
```bash
locust -f performance.py --host=https://simple-grocery-store-api.glitch.me
```
- `-f performance.py`: chỉ định file chứa script Locust.
- `--host=...`: địa chỉ API cần kiểm thử.

---
