import requests
import json
import time
import datetime
import os
import uuid
import subprocess
import re
import API_logo


# Cấu hình chung
LOG_FILE = "api_test.log"     # File log lưu kết quả các request
DELAY = 2                     # Thời gian chờ giữa các request (giây)
TIMEOUT = 10                  # Timeout cho mỗi request (giây)

def regex(url):
    # Xử lý path variables (ví dụ: /products/:productId)
    path_vars = re.findall(r':(\w+)', url)
    for var in path_vars:
        value = input(f"Nhập giá trị cho path variable '{var}': ").strip()
        # Nếu người dùng nhập giá trị thì thay thế, nếu không thì giữ nguyên placeholder
        if value:
            url = url.replace(f":{var}", value)
    
    # Xử lý query parameters (ví dụ: ?param1=value1&param2=value2)
    # Dùng regex bắt cả trường hợp có hoặc không có dấu "=" trong query parameter
    query_params = re.findall(r'([?&])([\w-]+)(=[^&]*)?', url)
    for sep, query, current in query_params:
        value = input(f"Nhập giá trị cho query parameter '{query}': ").strip()
        # Nếu có giá trị mới, thực hiện thay thế; nếu không thì giữ nguyên tham số ban đầu
        if value:
            # Sử dụng re.sub để thay thế toàn bộ query parameter
            url = re.sub(rf'([?&]){query}(=[^&]*)?', f'{sep}{query}={value}', url)
    
    return url

    
def send_request(method, url, headers=None, body=None):
    """Gửi request HTTP với timeout cố định."""
    try:
        if body is not None:
            response = requests.request(method, url, headers=headers, json=body, timeout=TIMEOUT)
        else:
            response = requests.request(method, url, headers=headers, timeout=TIMEOUT)
        return response
    except requests.exceptions.Timeout:
        print(f"Request to {url} timed out.")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Request to {url} failed: {e}")
        return None

def log_result(log_entry):
    """Ghi log kết quả mỗi request vào file LOG_FILE (mỗi dòng là 1 JSON)."""
    try:
        log_str = json.dumps(log_entry, ensure_ascii=False)
    except (TypeError, ValueError) as e:
        print(f"Lỗi chuyển đổi log_entry sang JSON: {e}")
        return
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(log_str + "\n")


def pretty_print_response(response):
    """In ra kết quả phản hồi. Nếu là JSON thì in đẹp."""
    if response is None:
        return
    print()
    print(f"Status : " ,response.status_code)
    content_type = response.headers.get('Content-Type', '')
    if 'application/json' in content_type:
        try:
            data = response.json()
            print(json.dumps(data, indent=2, ensure_ascii=False))
        except ValueError:
            print(response.text)
    else:
        print(response.text)

def write_allure_result(request_info, response, start_time, end_time):
    """
    Tạo file JSON mô phỏng kết quả test cho Allure theo cấu trúc tối thiểu.
    Chú ý:
      - Thêm các trường "uuid", "historyId", "fullName", "stage", "labels" cần thiết.
      - Lưu nội dung response thành file attachment riêng và chỉ lưu tên file trong trường "source".
    """
    test_name = f"{request_info.get('method', '').upper()} {request_info.get('url')}"
    if response is not None and response.status_code < 400:
        status = "passed"
    else:
        status = "failed"

    # Sinh UUID cho test
    test_uuid = str(uuid.uuid4())

    # Tạo file đính kèm chứa nội dung phản hồi (nếu có)
    attachment_file = None
    if response is not None:
        attachment_file = f"response_{str(uuid.uuid4())}.txt"
        attachment_path = os.path.join("allure-results", attachment_file)
        # Đảm bảo thư mục allure-results tồn tại
        if not os.path.exists("allure-results"):
            os.makedirs("allure-results")
        with open(attachment_path, "w", encoding="utf-8") as att_file:
            att_file.write(response.text)
    else:
        attachment_file = None

    # Tạo kết cấu JSON theo yêu cầu của Allure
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

    # Ghi file kết quả vào thư mục allure-results
    if not os.path.exists("allure-results"):
        os.makedirs("allure-results")
    file_name = os.path.join("allure-results", f"{test_uuid}-result.json")
    with open(file_name, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

def manual_mode():
    """Chế độ nhập thủ công thông tin request từ bàn phím."""
    method = input("Nhập method (GET, POST, PUT, DELETE,...): ").strip().upper()
    url = input("Nhập URL: ").strip()
    url = regex(url)
    headers_input = input("Nhập headers (định dạng JSON hoặc để trống): ").strip()
    body_input = input("Nhập body (định dạng JSON hoặc để trống): ").strip()

    headers = None
    body = None
    if headers_input:
        try:
            headers = json.loads(headers_input)
        except ValueError:
            print("Định dạng JSON cho headers không hợp lệ. Bỏ qua headers.")
    if body_input:
        try:
            body = json.loads(body_input)
        except ValueError:
            print("Định dạng JSON cho body không hợp lệ. Bỏ qua body.")

    request_info = {
        "method": method,
        "url": url,
        "headers": headers,
        "body": body
    }
    start_time = time.time()
    response = send_request(method, url, headers=headers, body=body)
    end_time = time.time()

    log_entry = {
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

    log_result(log_entry)
    write_allure_result(request_info, response, start_time, end_time)
    pretty_print_response(response)

def file_mode():
    """Chế độ dùng file JSON chứa danh sách request."""
    file_path = input("Nhập đường dẫn file JSON chứa danh sách request: ").strip()
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = f.read()
    except FileNotFoundError:
        print("Không thể mở file. Vui lòng kiểm tra đường dẫn.")
        return

    try:
        requests_list = json.loads(data)
    except ValueError:
        print("Nội dung file không phải JSON hợp lệ.")
        return

    if not isinstance(requests_list, list):
        print("File JSON không hợp lệ (cần là một list các request).")
        return

    for index, req in enumerate(requests_list, start=1):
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
        start_time = time.time()
        response = send_request(method, url, headers=headers, body=body)
        end_time = time.time()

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

        log_result(log_entry)
        write_allure_result(request_info, response, start_time, end_time)
        print(f"\nKết quả request #{index}:")
        pretty_print_response(response)
        print("-" * 50)
        if index < len(requests_list):
            time.sleep(DELAY)

def generate_allure_report():
    """
    Tạo báo cáo Allure bằng cách dùng các file trong thư mục 'allure-results'.
    Sau đó mở báo cáo bằng lệnh allure open.
    
    """
    try:
        #Thêm  allure = "Link đến file .bat" nếu sử dụng Windows
        subprocess.run(["allure", "generate", "allure-results", "--clean", "-o", "allure-report"], check=True)
        print("Báo cáo Allure đã được tạo thành công tại thư mục 'allure-report'.")
        # Mở báo cáo trong trình duyệt
        subprocess.run(["allure", "open", "allure-report"])
    except Exception as e:
        print("Có lỗi khi tạo báo cáo Allure:", e)

def main():
    """Menu chính cho phép lựa chọn chế độ hoặc thoát."""
    API_logo.logo()
    while True:
        print("Chọn chế độ ")
        print("1. Gửi 1 request")
        print("2. Dùng file list")
        print("3. Tạo báo cáo")
        print("4. Test hiệu năng ")
        print("Exit để thoát")
        choice = input().strip()
        if choice == '1':
            manual_mode()
        elif choice == '2':
            file_mode()
        elif choice == '3':
            generate_allure_report()
        elif choice == '4':
            subprocess.run(['locust', '-f', 'performanceForGorest.py', '--host=https://gorest.co.in'])
        elif choice.lower() == 'exit':
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng thử lại.")

if __name__ == "__main__":
    main()
