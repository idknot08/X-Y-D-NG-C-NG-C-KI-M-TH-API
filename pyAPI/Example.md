

---

## A. Chuẩn Bị

### 1. Tạo Tài Khoản (API Client)
- **Yêu cầu (Request):**
  - **Phương thức:** POST  
  - **URL:** `https://simple-grocery-store-api.glitch.me/api-clients`
  - **Body:**
    ```json
    {
      "clientName": "DragonZ",
      "clientEmail": "KTLT_KMA@example.com"
    }
    ```
- **Phản hồi (Response):**  
  Mã xác thực: `1618959c0f5e12e2cb59e335f8aacde2647ab730db17464223345875d232c569`

### 2. Tạo 2 Cart ID
- **Yêu cầu (Request):**
  - **Phương thức:** POST  
  - **URL:** `https://simple-grocery-store-api.glitch.me/carts`
- **Phản hồi (Response):**  
  - Cart ID 1: `NVhfs7Qh2WULTQ6UZMtTC`  
  - Cart ID 2: `7zIWb5iSkh4Vzz2BCo3iF`

### 3. Thêm Sản Phẩm Vào Cart
- **Yêu cầu (Request):**
  - **Phương thức:** POST  
  - **URL:** `https://simple-grocery-store-api.glitch.me/carts/:cartId/items`  
    *(Ví dụ: với cartId là `Qoc9HkvT-ykCB91m87Wyd`)*
  - **Body:**
    ```json
    {
      "productId": 4643
    }
    ```
- **Thực hiện:**  
  Tiếp tục thêm các sản phẩm với các `productId` lần lượt: 1225, 4646, 4641, 3674, 2585, 5851, 8739.

---

## B. Thực Hành

### 1. Kiểm Tra Xác Thực (Create a New Order)
- **Các Trường Hợp:**
  - **TH1:** Xác thực thành công
  - **TH2:** Xác thực lỗi  
  - **TH3:** Thiếu xác thực  
  
  
- **Tạo Đơn Hàng (Request POST):**
  - **URL:** `https://simple-grocery-store-api.glitch.me/orders`
  - **Parameters**

| Name            | Type   | In     | Required | Description                          |
| --------------- | ------ | ------ | -------- | ------------------------------------ |
| `Authorization` | string | header | Yes      | The bearer token of the API client.  |
| `cartId`        | string | body   | Yes      | The cart id                          |
| `customerName`  | string | body   | Yes      | The name of the customer.            |
| `comment`       | string | body   | No       | A comment associated with the order. |
    `{
    "authorization": "381ef47b7fc078cf92c32ebca8629d8756f87b5caa8b083362412388e5112e97"
    }`
  - **Body:**
    ```json
    {
      "cartId": "mba3gYboOFbe5inBrSWVs",
      "customerName": "Nhóm 7 L01"
    }
    ```
- **Xem Đơn Hàng (Request GET):**
  - **URL:** `https://simple-grocery-store-api.glitch.me/orders`
  - **Parameters**

| Name            | Type   | In     | Required | Description                                   |
| --------------- | ------ | ------ | -------- | --------------------------------------------- |
| `Authorization` | string | header | Yes      | Specifies the bearer token of the API client. |

  - **Header cần thêm:**
    ```json
    {
      "authorization": "bc095eeb55b61f627685899127d5e5922f0c4e79853458c9d04925fcdc904a4f"
    }
    ```

### 2. Kiểm Tra Params
#### a. Query Params
- **Trường hợp:**
  - **TH1:** Query params được cung cấp đầy đủ (thành công)
  - **TH2:** Thiếu 1 hoặc 2 params
  - **TH3:** Query params không hợp lệ
- **Lệnh phụ lấy thông tin sản phẩm:**
  - **URL:** `https://simple-grocery-store-api.glitch.me/products?category&results`  
  - **Parameters**

| Name        | Type    | In    | Required | Description                                                                                                                                          |
| ----------- | ------- | ----- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `category`  | string  | query | No       | Specifies the category of products you want to be returned. It can be one of: meat-seafood, fresh-produce, candy, bread-bakery, dairy, eggs, coffee. |
| `results`   | integer | query | No       | Specifies the number of results you want. Must be number between 1 and 20. By default, only 20 products will be displayed.                           |
| `available` | boolean | query | No       | Specifies the availability of the products. By default, all products will be displayed.                                                              |

    *(API này cũng được gửi khi thiếu cả 2 query params)*  
- **Kiểm tra:**  
  Sử dụng các kết hợp thiếu hoặc sai các query params `category` và `results`.

#### b. Path Variables
- **Trường hợp:**
  - **TH1:** Sử dụng path variables thành công
  - **TH2:** Sử dụng path variables sai
  - **TH3:** Không cung cấp path variables
- **Yêu cầu Xóa Sản Phẩm Trong Cart:**
  - **Phương thức:** DELETE  
  - **URL:** `https://simple-grocery-store-api.glitch.me/carts/:cartId/items/:itemId`  
  - **Parameters**

| Name        | Type    | In   | Required | Description               |
| ----------- | ------- | ---- | -------- | ------------------------- |
| `cartId`    | string  | path | Yes      | Specifies the cart id.    |
| `itemId`    | string  | path | Yes      | Specifies the item id.    |
| `productId` | integer | body | Yes      | Specifies the product id. |
| `quantity`  | integer | body | No       | Quantity                  |
    *(Sử dụng cartId và itemId thực tế)*
- **1 Cách Khác Để Kiểm Tra : Yêu Cầu Cập Nhật Đơn Hàng:**
  - **Phương thức:** PATCH  
  - **URL:** `https://simple-grocery-store-api.glitch.me/orders/:orderId`  
  - **Parameters**

| Name            | Type   | In     | Required | Description                          |
| --------------- | ------ | ------ | -------- | ------------------------------------ |
| `Authorization` | string | header | Yes      | The bearer token of the API client.  |
| `orderId`       | string | path   | Yes      | The order id.                        |
| `customerName`  | string | body   | No       | The name of the customer.            |
| `comment`       | string | body   | No       | A comment associated with the order. |
    *(Sử dụng orderId thực tế)*
- **Lệnh phụ:**
  - Xem các sản phẩm trong cart:  
    **URL:** GET `https://simple-grocery-store-api.glitch.me/carts/:cartId/items`
  - Xem các đơn hàng hiện có:  
    **URL:** GET `https://simple-grocery-store-api.glitch.me/orders`

### 3. Kiểm Tra Dữ Liệu (Register a New API Client)
- **Trường hợp:**
  - **TH1:** Gửi thông tin thành công (người dùng mới)
  - **TH2:** Gửi lại cùng `clientName` và `clientEmail` để kiểm tra trùng dữ liệu
  - **TH3:** Không điền `clientName` hoặc `clientEmail` để kiểm tra trường hợp thiếu thông tin
- **Yêu cầu (Request):**
  - **Phương thức:** POST  
  - **URL:** `https://simple-grocery-store-api.glitch.me/api-clients`
  - **Parameters**

The request body needs to be in JSON format.

| Name          | Type   | In   | Required | Description                            |
| ------------- | ------ | ---- | -------- | -------------------------------------- |
| `clientName`  | string | body | Yes      | The name of the API client.            |
| `clientEmail` | string | body | Yes      | The email address of the API client. * |
  - **Body:**
    ```json
    {
      "clientName": "Hello World",
      "clientEmail": "Python3.12@example.com"
    }
    ```




## C. Kiểm Tra Hiệu Suất

- **Thực hiện:**  
  Chạy file performance.py để kiểm tra hiệu suất

---