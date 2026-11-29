# Big Data với Apache Spark và ứng dụng phân tích bán hàng

Bản thiết kế lại: **32 slide, 4:3**, cho khoảng **14 phút 05 giây**, tính cả 45 giây demo. Bìa, font VnTeX, bảng màu xanh và footer tự động giữ theo v35. Không còn ngăn cách, thanh tiến trình hoặc ảnh demo đang biên dịch.

## Biên dịch

Từ thư mục repo:

```sh
./Slide_Apache_Spark_Beamer_Overleaf/build.sh
```

Script dùng latexmk/XeLaTeX hoặc Tectonic. PDF cuối là `main.pdf`; log và trung gian ở `build/`. Môi trường phiên kiểm tra dùng Tectonic 0.17.0 portable ở `/private/tmp/spark-tex/tectonic`; nơi khác cần cài XeLaTeX/latexmk hoặc Tectonic, hoặc đặt `TECTONIC=/path/to/tectonic`.

Trên Overleaf, tải toàn bộ thư mục dự án và chọn **XeLaTeX**, **main.tex**. Phải có font `.pfb/.tfm`, `unicode-vn.tex`, `theme.tex` và các section. `.latexmkrc` giữ cấu hình XeLaTeX; có thể dùng `latexmk -xelatex main.tex` khi môi trường đã sẵn sàng.

## Cấu trúc

- 1–2: bìa và nội dung chính.
- 3–6: Big Data.
- 7–18: section Apache Spark gồm hai phần: 2.1. Nền tảng và thực thi (7–11), 2.2. Xử lý dữ liệu và thư viện (12–18). Mục lục/header ghi rõ hai phần, không thêm trang ngăn cách; đã bỏ các câu chốt riêng cuối slide.
- 19–22: bốn ứng dụng chung đúng mục 2.6.1–2.6.4; không có Northwind.
- 23–26: Demo riêng, chứa dữ liệu/quy trình/kết quả Northwind và demo trực tiếp theo 2.6.5.
- 27–31: phần 5, Hadoop và tổng kết.
- 32: cảm ơn kèm tham khảo.

`application.tex` dựng riêng 4 slide ứng dụng bằng `./build.sh application`; `demo.tex` dựng riêng 4 slide Demo bằng `./build.sh demo`; `backup.tex` là nội dung dự phòng cũ, không thuộc main và không được biên tập cho bài mới.

## Bản sao và tài nguyên

`main.v35.tex` giữ entry cũ. Bản v35 đầy đủ nằm trong `../archive/v35-20261128/`: chuyển vào thư mục đó và chạy `./build.sh` nếu muốn tái dựng v35. Các `*.orig.tex` ban đầu cũng được giữ nguyên. Dùng main.tex để dựng bản hiện tại.

Ảnh demo vẫn ở `figures/` nhưng không nhúng vào PDF. Hai frame ảnh cuối `sections/demo_frames.tex` đều được comment và đánh dấu `TODO-DEMO`; chỉ mở lại sau khi chạy demo mới. Dữ liệu và ảnh gốc không bị chỉnh sửa.

## Kiểm tra và ghi chú

Từ repo chạy `python3 scripts/verify_deck.py` để kiểm tra số trang, từ, nhãn cấm, ảnh và bố cục Spark. Kiểm tra PDF và tạo ảnh rà soát bằng `.venv/bin/python scripts/verify_pdf.py` (cần PyMuPDF và Pillow); kết quả ở `tmp/deck-review/`. Ghi chú và phân công chỉ nằm ở `../NOTES_THUYET_TRINH.md`; ánh xạ 35→32 cùng giới hạn bằng chứng ở `../AUDIT.md`.

Repo thiếu mã ứng dụng, bốn CSV đầu vào và fixture tiny. Vì vậy không tuyên bố đã chạy lại toàn bộ Spark/Streamlit; số 53 và ví dụ thư rác đã bỏ. Không làm tròn thêm các KPI Northwind. Tectonic còn một thông báo seac do font Type 1 cũ; kiểm tra log/PDF để phân biệt thông báo này với lỗi bố cục.

Phần 3 chỉ theo 2.6.1–2.6.4; phần 4 Demo theo 2.6.5 của `../CSDL_BaoCao (1).pdf` (trang in 34–39). Mục lục và header hiện có đủ năm phần, gồm Demo riêng; không thêm trang ngăn cách.
