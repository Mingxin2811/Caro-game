# 🎮 Caro AI - Minimax + Alpha-Beta Pruning

## 📌 Giới thiệu

Đây là project xây dựng **trí tuệ nhân tạo cho game cờ Caro (Gomoku)** sử dụng:

* 🧠 Thuật toán **Minimax**
* ✂️ Kỹ thuật **Alpha-Beta Pruning**
* ⚡ Heuristic Evaluation để tối ưu hiệu suất

AI có khả năng:

* Tự động tìm nước đi tối ưu
* Chặn các nước nguy hiểm của người chơi
* Nhận diện các thế cờ mạnh như 3 mở, 4 mở

---

## 🚀 Công nghệ sử dụng

* **Ngôn ngữ:** Python
* **Thư viện:** Pygame
* **Thuật toán:** Minimax + Alpha-Beta Pruning

---

## 📂 Cấu trúc project

```
caro_ai/
│── main.py          # Chạy game (Pygame UI)
│── ai.py            # Minimax + Alpha-Beta + Heuristic
│── board.py         # Xử lý bàn cờ
│── utils.py         # Hàm hỗ trợ (sinh nước đi)
│── config.py        # Cấu hình game
│── README.md
```

---

## ⚙️ Cài đặt

### 1. Clone repository

```bash
git clone https://github.com/your-username/caro-ai.git
cd caro-ai
```

### 2. Cài thư viện cần thiết

```bash
pip install pygame
```

---

## ▶️ Cách chạy chương trình

```bash
python main.py
```

---

## 🎯 Cách chơi

* Click chuột vào bàn cờ để đặt quân (O - người chơi)
* AI sẽ tự động đánh (X - máy)
* Mục tiêu: tạo được **5 quân liên tiếp** (ngang/dọc/chéo)

---

## 🧠 Cách hoạt động của AI

### 🔹 Minimax

* Mô phỏng tất cả các nước đi có thể
* Giả định đối thủ luôn chơi tối ưu
* Chọn nước đi có lợi nhất

### 🔹 Alpha-Beta Pruning

* Cắt bỏ các nhánh không cần thiết
* Giảm số node phải duyệt
* Tăng tốc độ xử lý

### 🔹 Heuristic Evaluation

* Đánh giá bàn cờ dựa trên:

  * Số quân liên tiếp
  * Số đầu mở
  * Các thế nguy hiểm (3 mở, 4 mở)

---

## 📊 Output hiển thị (Console)

Sau mỗi lượt AI, chương trình sẽ in:

* Nước đi của AI
* Giá trị heuristic
* Thời gian xử lý
* Số node bị cắt tỉa

---

## 🎨 Tính năng

* ✅ Giao diện bàn cờ bằng Pygame
* ✅ Quân cờ X / O
* ✅ Nền bàn cờ màu gỗ
* ✅ Hiển thị thắng/thua
* ✅ Nút "Chơi lại"
* ✅ AI thông minh (biết tấn công & phòng thủ)

---

## ⚠️ Lưu ý

* Nếu AI chạy chậm → giảm `DEPTH` trong `config.py`

```python
DEPTH = 2
```

---

## 🔮 Hướng phát triển

* Nâng cấp AI (Deep Learning / Reinforcement Learning)
* Thêm chế độ chơi online
* Tối ưu heuristic nâng cao
* Thêm nhiều mức độ khó

---

## 📚 Tài liệu tham khảo

* Stuart Russell, Peter Norvig - *Artificial Intelligence: A Modern Approach*
* https://www.pygame.org/docs/
* https://www.geeksforgeeks.org/minimax-algorithm-in-game-theory-set-1-introduction/

---

## 👨‍💻 Tác giả

* <Nguyễn Minh Tâm> - <N23DCCN053>


---

## ⭐ Nếu thấy hữu ích

Hãy ⭐ repo để ủng hộ nhé!
