## **A. Hàm regex**
- **Chức năng :**
    - Hàm regex(url) có nhiệm vụ xử lý path variables và query parameters trong một URL bằng cách thay thế chúng với giá trị do người dùng nhập vào.

### 1. **Xử lý path variables**
Path variables là các phần trong URL có dạng `:variableName`. Ví dụ:
```
/products/:productId
```
- Hàm sử dụng **regex** `r':(\w+)'` để tìm tất cả các path variables trong `url`.
- Sau đó, duyệt qua danh sách path variables và yêu cầu người dùng nhập giá trị cho từng cái.
- Nếu người dùng nhập giá trị, nó sẽ thay thế `:variableName` bằng giá trị tương ứng.

Ví dụ:
```python
url = "/products/:productId"
# Nếu người dùng nhập "123" cho productId
# Kết quả: "/products/123"
```

### 2. **Xử lý query parameters**
Query parameters là các tham số trong URL, nằm sau dấu `?`, ví dụ:
```
/search?query=abc&page=2
```
- Dùng regex `r'([?&])([\w-]+)(=[^&]*)?'` để tìm các tham số query. Regex này tìm cả các tham số có giá trị (`param=value`) và tham số không có giá trị (`param`).
- Với mỗi query parameter, hàm yêu cầu người dùng nhập giá trị thay thế.
- Nếu có giá trị mới, nó sẽ thay thế giá trị cũ hoặc thêm giá trị nếu ban đầu tham số chưa có.

Ví dụ:
```python
url = "/search?query&page=2"
# Nếu người dùng nhập "hello" cho query
# Kết quả: "/search?query=hello&page=2"
```

---

### 3. **Tóm tắt hoạt động của hàm**
- Tìm và thay thế **path variables** bằng giá trị do người dùng nhập.
- Tìm và thay thế **query parameters** với giá trị mới từ người dùng.
- Giữ nguyên giá trị ban đầu nếu người dùng không nhập gì.

## **B. Hàm send_request**
- **Chức năng :**
   - Gửi yêu cầu HTTP tới URL đã cho với các tùy chọn được cung cấp.
   - Đảm bảo rằng yêu cầu sẽ không chờ đợi quá lâu nhờ vào tham số timeout.
   - Xử lý ngoại lệ để tránh trường hợp chương trình bị dừng đột ngột khi gặp lỗi kết nối hoặc lỗi timeout.
Đoạn code trên định nghĩa một hàm `send_request` dùng để gửi một yêu cầu HTTP với thời gian chờ (timeout) cố định. Dưới đây là giải thích chi tiết:

- **Tham số của hàm:**
   - **`method`**: Phương thức HTTP cần sử dụng (ví dụ: GET, POST, PUT, DELETE,...).
   - **`url`**: Đường dẫn URL mà yêu cầu sẽ được gửi tới.
   - **`headers`**: Tùy chọn, cho phép truyền thêm các header cho yêu cầu HTTP.
   - **`body`**: Tùy chọn, chứa dữ liệu (thường ở dạng JSON) sẽ được gửi đi cùng với yêu cầu.

- **Xử lý trong hàm:**
   - **Khối `try`:** Cố gắng gửi yêu cầu HTTP bằng cách sử dụng hàm `requests.request` từ thư viện `requests`.
     - Nếu biến `body` khác `None`, hàm sẽ gửi yêu cầu kèm theo dữ liệu JSON (sử dụng tham số `json=body`).
     - Nếu `body` là `None`, yêu cầu sẽ được gửi mà không có dữ liệu đi kèm.
     - Cả hai trường hợp đều sử dụng tham số `timeout=TIMEOUT` để đảm bảo rằng yêu cầu không bị treo quá lâu.
   - **Khối `except`**:
     - Nếu có lỗi timeout (`requests.exceptions.Timeout`), hàm sẽ in ra thông báo "Request to {url} timed out." và trả về `None`.
     - Nếu xảy ra các lỗi khác liên quan đến request (`requests.exceptions.RequestException`), hàm sẽ in ra thông báo lỗi chi tiết và trả về `None`.

---

## **C. Hàm log_result**

- **Chức năng :**
    Đoạn code định nghĩa hàm `log_result` với nhiệm vụ ghi thông tin log của mỗi request vào một file được xác định bởi biến `LOG_FILE`. Cụ thể:

- **Tham số đầu vào**:  
  - `log_entry`: Dữ liệu log (thường là một đối tượng dictionary) chứa thông tin của một request.

- **Quá trình ghi log**:  
  - Mở file `LOG_FILE` ở chế độ "append" (thêm dữ liệu vào cuối file) với mã hóa UTF-8. Đảm bảo rằng dữ liệu log mới sẽ được thêm vào sau dữ liệu đã có, không ghi đè lên nội dung cũ.
  - Chuyển đối tượng `log_entry` thành chuỗi JSON bằng `json.dumps(log_entry, ensure_ascii=False)`. Tham số `ensure_ascii=False` giúp cho các ký tự Unicode (như tiếng Việt) được giữ nguyên mà không bị chuyển đổi sang mã ASCII.
  - Ghi chuỗi JSON cùng với một ký tự xuống dòng (`\n`) vào file, đảm bảo rằng mỗi log được ghi trên một dòng riêng biệt.

---

## **D. Hàm pretty_print_response**

- **Chức năng :**
    In ra nội dung của phản hồi từ một HTTP request theo cách dễ đọc hơn, đặc biệt là khi nội dung trả về ở định dạng JSON. Cụ thể:

- **Kiểm tra phản hồi:**  
  Hàm bắt đầu bằng cách kiểm tra xem biến `response` có giá trị hay không. Nếu `response` là `None`, hàm sẽ trả về ngay mà không làm gì thêm, tránh lỗi khi cố gắng truy cập các thuộc tính của đối tượng không tồn tại.

- **Xác định loại nội dung:**  
  Dòng `content_type = response.headers.get('Content-Type', '')` lấy giá trị của header `Content-Type` từ phản hồi. Nếu header này không tồn tại, sẽ sử dụng chuỗi rỗng làm giá trị mặc định.

- **Xử lý JSON:**  
  - Nếu `Content-Type` chứa chuỗi `"application/json"`, hàm sẽ cố gắng chuyển nội dung của phản hồi thành đối tượng Python bằng cách gọi `response.json()`.
  - Nếu chuyển đổi thành công, hàm sử dụng `json.dumps` với tham số `indent=2` để in ra dữ liệu JSON theo dạng "đẹp" (có thụt lề 2 khoảng trắng), đồng thời `ensure_ascii=False` để giữ nguyên các ký tự Unicode (ví dụ tiếng Việt).
  - Nếu xảy ra lỗi (ví dụ như dữ liệu không hợp lệ, không thể chuyển thành JSON), ngoại lệ `ValueError` sẽ được bắt và hàm sẽ in ra nội dung text thô của phản hồi (`response.text`).

- **Xử lý các định dạng khác:**  
  Nếu `Content-Type` không chứa `"application/json"`, hàm sẽ in ra nội dung text của phản hồi trực tiếp.

---

## **E. Hàm write_allure_result**

- **Chức năng :**
    Tạo ra file JSON mô phỏng kết quả test cho Allure, dựa trên thông tin request, response và thời gian bắt đầu/kết thúc của test. 


### 1. Xác định tên test và trạng thái
- **Tên Test:**  
  - Dựa vào thông tin `request_info`, hàm lấy phương thức HTTP (`method`) và URL (`url`) để tạo thành tên test theo định dạng:  
    ```python
    test_name = f"{request_info.get('method', '').upper()} {request_info.get('url')}"
    ```  
    Ví dụ: "GET http://example.com/api".
- **Trạng thái Test:**  
  - Nếu có đối tượng `response` và mã trạng thái HTTP của nó nhỏ hơn 400 (tương đương với các phản hồi thành công), trạng thái được gán là `"passed"`. Ngược lại, nếu không có response hoặc mã lỗi >= 400, trạng thái sẽ là `"failed"`.

---

### 2. Sinh UUID cho test
- Hàm sử dụng `uuid.uuid4()` để tạo một mã UUID duy nhất cho test. Giá trị này được sử dụng cho các trường `"uuid"` và `"historyId"` trong file JSON kết quả:
  ```python
  test_uuid = str(uuid.uuid4())
  ```

---

### 3. Tạo file đính kèm chứa nội dung phản hồi (nếu có)
- **Kiểm tra `response`:**  
  - Nếu `response` khác `None`, hàm tạo một file đính kèm có tên theo định dạng `"response_<uuid>.txt"`. File này sẽ lưu toàn bộ nội dung text của `response`.
- **Đảm bảo thư mục tồn tại:**  
  - Trước khi ghi file, hàm kiểm tra xem thư mục `"allure-results"` có tồn tại hay không. Nếu chưa có, sẽ tạo thư mục này:
    ```python
    if not os.path.exists("allure-results"):
        os.makedirs("allure-results")
    ```
- **Ghi nội dung phản hồi vào file:**  
  - Mở file với chế độ ghi (`"w"`) và mã hóa UTF-8, sau đó ghi `response.text` vào file:
    ```python
    with open(attachment_path, "w", encoding="utf-8") as att_file:
        att_file.write(response.text)
    ```
- Nếu không có `response`, biến `attachment_file` vẫn được giữ là `None`.

---

### 4. Tạo kết cấu JSON theo yêu cầu của Allure
- **Các trường cần có:**  
  - `"uuid"`, `"historyId"`, `"name"`, `"fullName"`: Sử dụng UUID và tên test vừa tạo.
  - `"status"`: Trạng thái test đã xác định ở bước 1.
  - `"stage"`: Được gán giá trị `"finished"`, biểu thị test đã hoàn thành.
  - `"start"` và `"stop"`: Thời gian bắt đầu và kết thúc test, được chuyển đổi sang mili giây bằng cách nhân với 1000.
  - `"labels"`: Một danh sách chứa thông tin phân loại, ở đây có một label `"suite"` với giá trị `"API Test"`.
  - `"steps"`: Một danh sách rỗng, dự phòng cho các bước test chi tiết (nếu có).
  - `"attachments"`: Ban đầu là danh sách rỗng, sẽ thêm thông tin đính kèm nếu có file response.
- **Thêm thông tin đính kèm:**  
  - Nếu `attachment_file` có giá trị (tức là có phản hồi), hàm sẽ thêm một mục vào `"attachments"` với các thông tin:
    - `"name"`: Tên đính kèm (ở đây là `"Response"`).
    - `"source"`: Tên file chứa nội dung phản hồi.
    - `"type"`: Loại file, ở đây là `"text/plain"`.
- **Cấu trúc JSON hoàn chỉnh:**
  ```python
  result = {
      "uuid": test_uuid,
      "historyId": test_uuid,
      "name": test_name,
      "fullName": test_name,
      "status": status,
      "stage": "finished",
      "start": int(start_time * 1000),
      "stop": int(end_time * 1000),
      "labels": [
          {"name": "suite", "value": "API Test"}
      ],
      "steps": [],
      "attachments": []
  }
  if attachment_file:
      result["attachments"].append({
          "name": "Response",
          "source": attachment_file,
          "type": "text/plain"
      })
  ```

---

### 5. Ghi file kết quả vào thư mục "allure-results"
- Trước khi ghi file kết quả, hàm kiểm tra và tạo lại thư mục `"allure-results"` nếu chưa tồn tại.
- File JSON kết quả được đặt tên theo định dạng `"{test_uuid}-result.json"` và lưu trong thư mục `"allure-results"`.
- Sử dụng `json.dump` để ghi dữ liệu JSON vào file với định dạng đẹp (có thụt lề 2 khoảng trắng và giữ nguyên ký tự Unicode):
  ```python
  with open(file_name, "w", encoding="utf-8") as f:
      json.dump(result, f, ensure_ascii=False, indent=2)
  ```

---
## **F. Hàm manual_mode**
- **Chức năng**
    Cho phép người dùng nhập thủ công thông tin của một HTTP request từ bàn phím, sau đó thực hiện request, ghi log và hiển thị kết quả. Dưới đây là giải thích chi tiết các bước thực hiện trong hàm:

---

### 1. Nhập Thông Tin Request
- **Nhập Method:**  
  Sử dụng `input()` để người dùng nhập phương thức (ví dụ: GET, POST, PUT, DELETE,...) và chuyển tất cả về chữ in hoa với `.strip().upper()`.
  
- **Nhập URL:**  
  Người dùng nhập địa chỉ URL của request. Hàm sử dụng `.strip()` để loại bỏ khoảng trắng dư thừa.

- **Nhập Headers và Body:**  
  - Người dùng có thể nhập chuỗi JSON cho headers hoặc body.  
  - Nếu không nhập gì (chuỗi rỗng), các biến `headers` và `body` sẽ được giữ giá trị `None`.

---

### 2. Xử Lý Dữ Liệu JSON Cho Headers và Body
- **Headers:**  
  Nếu chuỗi nhập vào không rỗng, hàm cố gắng chuyển đổi chuỗi đó sang đối tượng Python (thường là dictionary) qua `json.loads()`.  
  Nếu xảy ra lỗi (ví dụ: chuỗi không phải định dạng JSON hợp lệ), sẽ in ra thông báo lỗi và bỏ qua (giữ `headers = None`).

- **Body:**  
  Tương tự, nếu chuỗi nhập vào không rỗng, hàm cố gắng chuyển chuỗi đó thành một đối tượng Python qua `json.loads()`.  
  Nếu không hợp lệ, thông báo lỗi được in ra và `body` được giữ là `None`.

---

### 3. Chuẩn Bị Thông Tin Request và Gửi Request
- **Tạo Dictionary Request Info:**  
  Tạo đối tượng `request_info` chứa các trường: `"method"`, `"url"`, `"headers"`, `"body"`.  
  Đây là thông tin cần thiết để mô tả request mà sau này cũng được sử dụng để ghi kết quả cho Allure.

- **Ghi Nhận Thời Gian Thực Hiện Request:**  
  - Lấy thời gian bắt đầu trước khi gửi request bằng `time.time()`.
  - Gọi hàm `send_request(method, url, headers=headers, body=body)` để gửi HTTP request.
  - Sau khi nhận được phản hồi, lưu thời gian kết thúc bằng `time.time()`.

---

### 4. Tạo Log Entry Cho Request
- **Tạo Dictionary Log Entry:**  
  Gồm các trường:
  - `"method"`, `"url"`, `"headers"`, `"body"`: Thông tin từ request.
  - `"status_code"`: Lấy mã trạng thái của response (nếu có), nếu không có thì là `None`.
  - `"response"`: Ban đầu là `None`, sẽ được gán sau khi xử lý phản hồi.
  - `"error"`: Ban đầu là `None`, nếu request thất bại sẽ được ghi thông báo lỗi.
  - `"timestamp"`: Ghi lại thời gian hiện tại dưới dạng chuỗi (sử dụng `datetime.datetime.now()`).

- **Xử Lý Nội Dung Response:**  
  Nếu có phản hồi (`response` không phải `None`):
  - Cố gắng chuyển nội dung phản hồi sang định dạng JSON qua `response.json()`.  
  - Nếu không phải định dạng JSON hợp lệ (ném ra ngoại lệ `ValueError`), lưu trực tiếp nội dung text (`response.text`).
  
  Nếu không có response, trường `"error"` được gán giá trị `"Request failed"`.

---

### 5. Ghi Log và Ghi Kết Quả Cho Allure
- **Ghi Log:**  
  Gọi hàm `log_result(log_entry)` để ghi thông tin log của request vào file log (mỗi dòng là 1 JSON).

- **Ghi Kết Quả Allure:**  
  Gọi hàm `write_allure_result(request_info, response, start_time, end_time)` để tạo file JSON theo cấu trúc của Allure. File này mô phỏng kết quả test, lưu thông tin như UUID, thời gian bắt đầu/kết thúc, trạng thái, và đính kèm nội dung phản hồi nếu có.

---

### 6. Hiển Thị Kết Quả Phản Hồi
- **In Phản Hồi:**  
  Cuối cùng, gọi hàm `pretty_print_response(response)` để in kết quả của phản hồi ra màn hình.  
  - Nếu nội dung là JSON, nó sẽ được in ra một cách có định dạng (indent) giúp dễ đọc.  
  - Nếu không phải JSON, nội dung text sẽ được in trực tiếp.


---
## **G. Hàm file_mode**
- **Chức năng:**
    Cho phép người dùng nhập vào đường dẫn của một file JSON chứa danh sách các request, sau đó thực hiện tuần tự từng request có trong file đó. Dưới đây là giải thích chi tiết các bước thực hiện:


### 1. Nhập và đọc file JSON
- **Nhập đường dẫn file:**  
  Hàm yêu cầu người dùng nhập đường dẫn của file chứa danh sách request. Dữ liệu được nhập được làm sạch (loại bỏ khoảng trắng thừa) bằng `strip()`.
  ```python
  file_path = input("Nhập đường dẫn file JSON chứa danh sách request: ").strip()
  ```
- **Đọc file:**  
  Sử dụng `open()` với chế độ đọc (`'r'`) và mã hóa `utf-8` để mở file. Nếu file không tồn tại, bắt ngoại lệ `FileNotFoundError` và in thông báo lỗi, sau đó thoát hàm.
  ```python
  try:
      with open(file_path, 'r', encoding='utf-8') as f:
          data = f.read()
  except FileNotFoundError:
      print("Không thể mở file. Vui lòng kiểm tra đường dẫn.")
      return
  ```

---

### 2. Phân tích nội dung JSON
- **Chuyển đổi chuỗi JSON thành đối tượng Python:**  
  Dữ liệu đọc được từ file được chuyển đổi thành đối tượng Python (dự kiến là một list) bằng `json.loads()`. Nếu dữ liệu không phải JSON hợp lệ, in thông báo lỗi và thoát hàm.
  ```python
  try:
      requests_list = json.loads(data)
  except ValueError:
      print("Nội dung file không phải JSON hợp lệ.")
      return
  ```
- **Kiểm tra cấu trúc dữ liệu:**  
  Nếu dữ liệu không phải là một list, in thông báo lỗi vì file cần chứa danh sách các request.
  ```python
  if not isinstance(requests_list, list):
      print("File JSON không hợp lệ (cần là một list các request).")
      return
  ```

---

### 3. Lặp qua danh sách các request
- **Duyệt từng request:**  
  Sử dụng `enumerate` (với chỉ số bắt đầu từ 1) để xử lý từng request trong danh sách. Mỗi phần tử trong danh sách được coi là một dictionary chứa các thông tin như `method`, `url`, `headers` và `body`.
  ```python
  for index, req in enumerate(requests_list, start=1):
  ```

---

### 4. Xử lý từng request
- **Trích xuất thông tin request:**  
  - Lấy phương thức (`method`), chuyển thành chuỗi, làm sạch và chuyển thành chữ in hoa.
  - Lấy URL, headers và body từ dictionary request.
  - Tạo dictionary `request_info` chứa các thông tin này để sử dụng sau này khi ghi kết quả cho Allure.
  ```python
  method = str(req.get("method", "")).strip().upper()
  url = req.get("url")
  headers = req.get("headers")
  body = req.get("body")
  request_info = {
      "method": method,
      "url": url,
      "headers": headers,
      "body": body
  }
  ```

- **Ghi nhận thời gian và gửi request:**  
  - Lấy thời gian bắt đầu trước khi gửi request bằng `time.time()`.
  - Gọi hàm `send_request()` để gửi HTTP request với các tham số tương ứng.
  - Lấy thời gian kết thúc sau khi nhận được phản hồi.
  ```python
  start_time = time.time()
  response = send_request(method, url, headers=headers, body=body)
  end_time = time.time()
  ```

- **Tạo log entry cho request:**  
  Tạo một dictionary `log_entry` chứa các thông tin quan trọng của request và response:
  - `request_index`: Số thứ tự của request.
  - `method`, `url`, `headers`, `body`: Các thông tin đã nhập.
  - `status_code`: Mã trạng thái HTTP từ response (nếu có).
  - `response`: Ban đầu là `None`, sau đó sẽ cố gắng chuyển nội dung response thành JSON, nếu không thành công thì dùng text.
  - `error`: Nếu không có response, ghi lỗi "Request failed".
  - `timestamp`: Thời gian thực hiện hiện tại.
  ```python
  log_entry = {
      "request_index": index,
      "method": method,
      "url": url,
      "headers": headers,
      "body": body,
      "status_code": response.status_code if response else None,
      "response": None,
      "error": None,
      "timestamp": str(datetime.datetime.now())
  }
  if response:
      try:
          log_entry["response"] = response.json()
      except ValueError:
          log_entry["response"] = response.text
  else:
      log_entry["error"] = "Request failed"
  ```

- **Ghi log và ghi kết quả cho Allure:**  
  - Gọi hàm `log_result(log_entry)` để lưu log vào file (mỗi dòng là một JSON).
  - Gọi hàm `write_allure_result(request_info, response, start_time, end_time)` để tạo file JSON mô phỏng kết quả test theo chuẩn Allure.
  ```python
  log_result(log_entry)
  write_allure_result(request_info, response, start_time, end_time)
  ```

- **In kết quả của request:**  
  - In ra thông báo chỉ rõ số thứ tự của request.
  - Gọi hàm `pretty_print_response(response)` để in phản hồi một cách dễ đọc (nếu là JSON, nó sẽ được in đẹp).
  - In ra một đường kẻ để phân cách kết quả giữa các request.
  ```python
  print(f"\nKết quả request #{index}:")
  pretty_print_response(response)
  print("-" * 50)
  ```


### 5. Delay giữa các request
- Nếu số thứ tự hiện tại chưa phải request cuối cùng, hàm sẽ dừng một khoảng thời gian (được xác định bởi biến toàn cục `DELAY`) trước khi chuyển sang request tiếp theo.
  ```python
  if index < len(requests_list):
      time.sleep(DELAY)
  ```


---
## **H. Hàm main**
- **Chức năng :**
    Hàm main() đóng vai trò là giao diện điều khiển chính cho chương trình, cho phép người dùng lựa chọn giữa các chế độ hoạt động khác nhau hoặc thoát chương trình.


### 1. Vòng lặp Menu Chính

- **Vòng lặp vô hạn:**  
  Hàm sử dụng `while True:` để tạo một vòng lặp vô hạn, nghĩa là menu sẽ được hiển thị liên tục cho đến khi người dùng chọn thoát.  
  ```python
  while True:
      ...
  ```

- **Hiển thị Menu:**  
  Trong mỗi vòng lặp, chương trình in ra các lựa chọn sau:
  - "1. Gửi 1 request": Cho phép gửi một request đơn lẻ theo chế độ nhập thủ công.
  - "2. Dùng file list": Cho phép gửi nhiều request từ một file JSON chứa danh sách các request.
  - "3. Tạo báo cáo": Cho phép tạo báo cáo (có thể là báo cáo Allure dựa trên các kết quả đã lưu).
  - "Exit để thoát": Lựa chọn để kết thúc chương trình.
  ```python
  print("Chọn chế độ ")
  print("1. Gửi 1 request")
  print("2. Dùng file list")
  print("3. Tạo báo cáo")
  print("Exit để thoát")
  ```

- **Nhận lựa chọn của người dùng:**  
  Hàm dùng `input().strip()` để nhận lựa chọn từ bàn phím và loại bỏ khoảng trắng thừa.
  ```python
  choice = input().strip()
  ```

---

### 2. Xử Lý Lựa Chọn

- **Nếu người dùng chọn '1':**  
  Gọi hàm `manual_mode()` để chuyển sang chế độ nhập thủ công thông tin request. Trong chế độ này, người dùng sẽ nhập trực tiếp thông tin (method, URL, headers, body) từ bàn phím.
  ```python
  if choice == '1':
      manual_mode()
  ```

- **Nếu người dùng chọn '2':**  
  Gọi hàm `file_mode()` để chuyển sang chế độ dùng file. Chế độ này đọc một file JSON chứa danh sách các request và gửi từng request theo thứ tự.
  ```python
  elif choice == '2':
      file_mode()
  ```

- **Nếu người dùng chọn '3':**  
  Gọi hàm `generate_allure_report()` để tạo báo cáo dựa trên các kết quả test đã được lưu trữ. (Lưu ý: Hàm này cần được định nghĩa ở nơi khác trong chương trình.)
  ```python
  elif choice == '3':
      generate_allure_report()
  ```

- **Nếu người dùng nhập "exit":**  
  So sánh lựa chọn sau khi chuyển sang chữ thường (`choice.lower()`) với "exit". Nếu khớp, in ra thông báo thoát chương trình và dùng `break` để thoát vòng lặp, từ đó kết thúc chương trình.
  ```python
  elif choice.lower() == 'exit':
      print("Đã thoát chương trình.")
      break
  ```

- **Nếu lựa chọn không hợp lệ:**  
  Nếu lựa chọn của người dùng không khớp với bất kỳ trường hợp nào ở trên, chương trình sẽ in ra thông báo "Lựa chọn không hợp lệ, vui lòng thử lại." và vòng lặp tiếp tục hiển thị menu.
  ```python
  else:
      print("Lựa chọn không hợp lệ, vui lòng thử lại.")
  ```

---

