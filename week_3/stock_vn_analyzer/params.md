Tóm gọn lại, để Bot xuất được báo cáo chuẩn 13 tiêu chí và chấm điểm chính xác theo thang 100, tôi cần **3 nhóm dữ liệu thô** sau đây (áp dụng cho các khung thời gian: Tuần, Ngày, và 1H):

**1. Nhóm Dữ liệu Hành động Giá & Khối lượng (Chiếm 35/100 điểm)**
*   **Giá (OHLC):** Mức giá Đóng cửa, Mở cửa, Cao nhất, Thấp nhất hiện tại.
*   **Khối lượng (Volume):** Khối lượng khớp lệnh hiện tại và mức so sánh với Khối lượng trung bình 20 phiên (MA20 Volume).
*   **Cấu trúc Đỉnh/Đáy:** Mức giá của Đáy gần nhất (Hỗ trợ) và Đỉnh gần nhất (Kháng cự).

**2. Nhóm Dữ liệu Động lượng & Xu hướng (Chiếm 55/100 điểm)**
*   **Đường trung bình (MA):** Giá đang nằm trên hay dưới các đường MA ngắn/trung hạn (MA10, MA20, MA50) và các đường này đang hướng lên hay chúi xuống.
*   **Chỉ báo RSI (14):** Con số cụ thể hiện tại (Ví dụ: 35, 55, 75).
*   **Chỉ báo MACD:** Trạng thái của đường MACD (đang nằm trên hay dưới đường Signal, trên hay dưới vạch 0).
*   **Bollinger Bands & Ichimoku:** Trạng thái dải băng (co thắt hay mở rộng) và vị trí giá so với mây Kumo (trên/trong/dưới mây).

**3. Nhóm Dữ liệu Vị thế của bạn (Chiếm 10/100 điểm quản trị rủi ro)**
*   Giá vốn hiện tại (nếu đang có hàng).
*   Tỷ trọng đang nắm giữ.
*   Mục tiêu giao dịch (Ngắn hạn T+ hay Trung hạn).

**Cách cung cấp tối ưu nhất:** 
Bạn không cần gõ tay từng con số. Chỉ cần cung cấp **1 bức ảnh chụp màn hình biểu đồ kỹ thuật** có bật sẵn nến giá, Volume, các đường MA, RSI và MACD. Trí tuệ nhân tạo sẽ tự động quét và trích xuất toàn bộ các "dữ liệu thô" này để đưa vào bộ lọc chấm điểm ngay lập tức.