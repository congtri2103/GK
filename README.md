# Big Data với Apache Spark và ứng dụng phân tích bán hàng

Bộ slide Beamer tiếng Việt, 32 trang, tỉ lệ 4:3. Nhóm lớp K68A4, Trường Đại học Khoa học Tự nhiên, ĐHQGHN.

- [PDF slide mới nhất](Slide_Apache_Spark_Beamer_Overleaf/main.pdf)
- [Mã nguồn LaTeX](Slide_Apache_Spark_Beamer_Overleaf/main.tex)
- [Hướng dẫn biên dịch và Overleaf](Slide_Apache_Spark_Beamer_Overleaf/README_Overleaf.md)
- [Báo cáo tham chiếu](CSDL_BaoCao%20%281%29.pdf)
- [Ánh xạ và kiểm tra nội dung](AUDIT.md)
- [Ghi chú thuyết trình, thời lượng và phân công](NOTES_THUYET_TRINH.md)

## Biên dịch

```sh
./Slide_Apache_Spark_Beamer_Overleaf/build.sh
```

Cần XeLaTeX/latexmk hoặc Tectonic. Trên Overleaf, chọn `main.tex` và trình biên dịch XeLaTeX.

## Nội dung

1. Big Data
2. Apache Spark: 2.1. Nền tảng và thực thi (slide 7–11); 2.2. Xử lý dữ liệu và thư viện (slide 12–18)
3. Ứng dụng của Spark: mục 2.6.1–2.6.4, slide 19–22
4. Demo Northwind riêng: mục 2.6.5, slide 23–26
5. So sánh với Hadoop và tổng kết

Bản hiện tại đã bỏ các câu chốt riêng ở đáy slide. Ảnh demo gốc vẫn được lưu trong nguồn nhưng không nhúng vào PDF. Các bản sao trước khi sửa ở `archive/`; bản 35 trang đầy đủ ở `archive/v35-20261128/`.

Kiểm tra nội dung bằng `python3 scripts/verify_deck.py`. Kiểm tra và render PDF bằng `python3 scripts/verify_pdf.py` khi đã cài PyMuPDF và Pillow. Thư mục tạm, môi trường Python và log biên dịch không được đưa vào Git.
