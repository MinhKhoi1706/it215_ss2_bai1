"""
    phân tích
    luồng xử lý: Gọi /getStudents ➔ Hàm get_students() chạy ➔ Biến mảng students bị ép thành chuỗi bằng str() ➔ Nối chuỗi văn bản và trả về kết quả Plain Text cho Client
    vì trả về dạng chuỗi khiến Frontend chỉ nhận được một khối chữ liền mạch, không thể bóc tách
    /getStudents chứa động từ (get). Chuẩn REST API chỉ sử dụng danh từ (số nhiều) đại diện cho tài nguyên
"""
from fastapi import FastAPI

app = FastAPI()

students = ["An", "Binh", "Cuong"]

@app.get("/students")
def get_students():
    return students