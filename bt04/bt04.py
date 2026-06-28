from fastapi import FastAPI

app = FastAPI()

# Danh sách sách có kèm theo dữ liệu bẩn để test các bẫy phòng thủ
books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20},
    {"id": 6, "title": "Java Basic"},                 # Thiếu trường quantity
    {"id": 7, "title": "Spring Boot", "quantity": -2}  # Trường quantity âm
]

@app.get("/books/low-stock")
def get_low_stock_books():
    """
    API Endpoint kiểm tra và trả về danh sách các sách sắp hết hàng (quantity <= 5).
    Đã được cấu hình phòng thủ chống sập hệ thống khi gặp dữ liệu lỗi.
    """
    low_stock_books = []
    
    for book in books:
        # BẪY 1: Sách bị thiếu trường 'quantity' -> Bỏ qua, không xử lý
        if "quantity" not in book:
            continue
            
        # BẪY 2: Sách có 'quantity' mang giá trị âm -> Dữ liệu không hợp lệ -> Bỏ qua
        if book["quantity"] < 0:
            continue
            
        # LOGIC NGHIỆP VỤ: Lấy các sách sắp hết hàng (nhỏ hơn hoặc bằng 5)
        if book["quantity"] <= 5:
            low_stock_books.append(book)
            
    # RÀNG BUỘC: Nếu sau khi lọc, danh sách rỗng thì thông báo thích hợp cho thủ kho
    if not low_stock_books:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }
        
    # Trả về kết quả JSON chuẩn hóa thành công cho Frontend hiển thị
    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock_books
    }