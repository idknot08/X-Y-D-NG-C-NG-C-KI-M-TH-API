from locust import HttpUser, task, between

class GroceryStoreAPITest(HttpUser):
    wait_time = between(1, 3)  # Thời gian chờ giữa các request (1-3 giây)

    @task(2)
    def get_all_products(self):
        # Lấy danh sách sản phẩm
        self.client.get("/products")

    @task(2)
    def get_single_product(self):
        # Lấy thông tin của sản phẩm với id=4643
        self.client.get("/products/4643")

    @task(1)
    def add_new_cart(self):
        # Tạo một giỏ hàng mới
        self.client.post("/carts")

    @task(1)
    def get_cart_items(self):
        # Lấy thông tin giỏ hàng có sẵn với id=12345 (demo id)
        self.client.get("/carts/12345/items")


# locust -f performance.py --host=https://simple-grocery-store-api.glitch.me
