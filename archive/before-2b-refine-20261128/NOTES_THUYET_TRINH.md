# Ghi chú thuyết trình – bản 31 slide

Lời dẫn là gợi ý tự nhiên, không đọc nguyên văn. Mỗi slide có 2–3 câu; đoạn [Sources] không đọc thành lời. Thời lượng là kế hoạch, chưa tập dượt.

| Người | Phụ trách | Thời gian nói |
|---|---|---|
| Phạm Nhật Quang | Slide 3–6; giới thiệu 1–2 | 1 phút 50 giây + 25 giây mở đầu |
| Trần Xuân Vũ | Slide 7–11 | 2 phút 15 giây |
| Nguyễn Ngọc Tuấn | Slide 12–18 | 3 phút 05 giây |
| Nguyễn Công Trí | Slide 19–25 | 3 phút + tối đa 45 giây demo |
| Nguyễn Minh Thao | Slide 26–31 | 2 phút 30 giây |

Tổng phần nói **13 phút 05 giây**; tính cả demo là **13 phút 50 giây**. Nhãn phân công chỉ có trong file này; trên slide chỉ có tên thành viên ở bìa.

## Slide 1. Bìa (10 giây)

Giới thiệu chủ đề, nhóm và mục tiêu của bài trong một câu. Người nghe sẽ theo dõi cách dữ liệu bán hàng được biến thành báo cáo, rồi đánh giá lựa chọn công cụ.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.

## Slide 2. Nội dung chính (15 giây)

Nêu mạch từ yêu cầu dữ liệu đến Spark, Northwind và đánh giá Hadoop. Demo là chặng để kiểm tra những gì vừa giải thích, không phải một ứng dụng tách rời bài học.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.

## Slide 3. Big Data vượt khả năng xử lý hiện có (25 giây)

Big Data được đánh giá tương đối với giải pháp hiện có: một tập dữ liệu có thể khó vì dung lượng, tốc độ hoặc độ phức tạp. Lần lượt giải thích năm đặc trưng 5V và nhấn mạnh dữ liệu phải đáng tin mới phục vụ được mục tiêu. Mốc đánh giá thực tế là thời gian, chi phí và tài nguyên, không phải một ngưỡng dung lượng chung.

[Sources]
https://doi.org/10.6028/NIST.SP.1500-1r2

## Slide 4. Nhu cầu thực tế dẫn đến khó khăn kỹ thuật (30 giây)

Từ bốn câu hỏi trong bán lẻ, ngân hàng, y tế và tiếp thị, chỉ ra vì sao cùng dữ liệu nhưng yêu cầu xử lý khác nhau. Khi vượt RAM, khác lược đồ, sai khóa hay trễ sự kiện, kết quả có thể chậm hoặc sai. Vì thế phải chốt câu hỏi nghiệp vụ trước khi chọn công cụ.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.

## Slide 5. Theo lô và theo luồng đáp ứng nhịp khác nhau (25 giây)

Báo cáo doanh thu tháng dùng tập dữ liệu hữu hạn đã chốt, còn cảnh báo giao dịch cần xử lý khi sự kiện đang đến. Với luồng, trạng thái và sự kiện đến muộn phải được quản lý thêm ngoài chất lượng dữ liệu. Northwind trong bài là bước minh họa theo lô, chưa phải hệ thống luồng thật.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.

## Slide 6. Công cụ Big Data để lại nhu cầu phối hợp (30 giây)

Phân biệt nơi lưu dữ liệu, hạ tầng cấp tài nguyên, bộ máy tính toán và công cụ phân tích. Nhu cầu bán hàng còn đòi hỏi ghép bốn nguồn, tổng hợp và đổi bộ lọc mà có thể tái dùng kết quả. Đây là lý do chuyển sang Spark và giao phần trình bày cho người tiếp theo.

**Bàn giao:** Phạm Nhật Quang bàn giao cho Trần Xuân Vũ trước slide 7.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.

## Slide 7. Spark dùng chung lõi cho nhiều kiểu xử lý (25 giây)

Spark Core là nền thực thi chung cho SQL/DataFrame và các thư viện mở rộng. Nhắc ngắn các API Python, Scala, Java, R, SQL và nguồn gốc AMPLab, Berkeley năm 2009. DAG biểu diễn công việc bằng đồ thị có hướng không chu trình; ví dụ sắp dùng là cộng số tiền bán hàng theo quốc gia.

[Sources]
https://spark.apache.org/docs/3.5.8/

## Slide 8. Driver điều phối, executor tính toán (30 giây)

Driver nhận chương trình và điều phối task, cluster manager cấp tài nguyên, còn executor tính toán và có thể giữ cache. Standalone, YARN và Kubernetes là các lựa chọn quản lý cụm; lưu trữ dùng chung trao đổi dữ liệu với executor. local[4] của demo chỉ dùng bốn luồng trên một máy Windows, không chứng minh khả năng chạy cụm.

[Sources]
https://spark.apache.org/docs/3.5.8/cluster-overview.html

## Slide 9. PySpark bắt đầu từ một phiên làm việc (20 giây)

Tạo môi trường ảo cho Python 3.11, cài pyspark==3.5.8 và chuẩn bị JDK 17/JAVA_HOME trước khi chạy bốn dòng mã. getOrCreate tạo hoặc dùng lại SparkSession, phép đếm range(5) phải bằng 5 để biết môi trường cơ bản đã hoạt động. Nếu import lỗi thì xem interpreter và gói đã cài; nếu gateway lỗi thì xem Java và JAVA_HOME.

[Sources]
https://spark.apache.org/docs/3.5.8/

## Slide 10. RDD chia dữ liệu để xử lý song song (30 giây)

Trong minh họa, mỗi dòng đã được chuyển thành cặp Country và Amount từ lượng nhân giá. Hai partition phân phối ba cặp dữ liệu và reduceByKey cộng theo Country, nên France là 40 cộng 40 bằng 80, Germany là 30. RDD bất biến, lineage hỗ trợ tính lại, cache/persist giữ kết quả còn checkpoint lưu bền để cắt chuỗi dài.

[Sources]
https://spark.apache.org/docs/3.5.8/rdd-programming-guide.html

## Slide 11. Spark chỉ tính toán khi có yêu cầu (30 giây)

Transformation mới khai báo phép tính, còn action như count hoặc collect kích hoạt thực thi và có thể sinh nhiều job. Sơ đồ minh họa một job có hai stage, trong đó map chuẩn bị cặp Country/Amount trước khi shuffle đưa cùng quốc gia về để cộng. Mỗi stage đều có task xử lý partition, không được đồng nhất partition với máy; sau đây chuyển từ lõi sang cách mô tả bảng.

**Bàn giao:** Trần Xuân Vũ bàn giao cho Nguyễn Ngọc Tuấn trước slide 12.

[Sources]
https://spark.apache.org/docs/3.5.8/rdd-programming-guide.html

## Slide 12. DataFrame/SQL diễn đạt truy vấn dạng bảng (35 giây)

Lõi đã thực thi song song được, DataFrame bổ sung lược đồ cột để mô tả dữ liệu dạng bảng. Bảng minh họa có Amount bằng Quantity nhân Price, và cả API groupBy/sum lẫn SQL qua view tạm s đều trả France 80, Germany 30. PySpark không có typed Dataset như Scala/Java, nhưng DataFrame và SQL dùng chung bộ máy truy vấn.

[Sources]
https://spark.apache.org/docs/3.5.8/sql-programming-guide.html

## Slide 13. Nhiều nguồn dữ liệu cùng thành DataFrame (25 giây)

Cùng bảng France/Germany có thể được đọc từ CSV hoặc Parquet, rồi xử lý như một DataFrame. CSV cần khai báo kiểu, JSON có thể lồng cấu trúc, Parquet lưu theo cột và giữ schema; JDBC đọc cơ sở dữ liệu quan hệ còn Hive dùng catalog/metastore để tra bảng. Định dạng và hệ thống lưu trữ là hai thuộc tính khác nhau, và lựa chọn này ảnh hưởng độ tin cậy kiểu dữ liệu lẫn chi phí đọc.

[Sources]
https://spark.apache.org/docs/3.5.8/sql-data-sources.html

## Slide 14. Catalyst và AQE tối ưu truy vấn (30 giây)

Với truy vấn tổng Amount theo Country, Catalyst phân giải cột/kiểu, tối ưu logic và tạo kế hoạch vật lý. Bộ lọc có thể được đẩy xuống nguồn, cột thừa có thể không được đọc và chiến lược nối được chọn theo thông tin sẵn có; AQE điều chỉnh thêm nhờ thống kê lúc chạy. Dùng explain("formatted") để quan sát và ưu tiên biểu thức dựng sẵn thay cho hàm Python tùy ý khi có thể.

[Sources]
https://spark.apache.org/docs/3.5.8/sql-performance-tuning.html

## Slide 15. Streaming xử lý dữ liệu đang đến (25 giây)

Các đơn bán hàng mới có thể được xem như những dòng bổ sung vào bảng tăng dần của Structured Streaming. Hai mốc 10:00:10, 10:00:40 cùng thuộc cửa sổ [10:00,10:01), còn 10:01:05 thuộc cửa sổ sau; watermark quản lý trạng thái theo event time và ngưỡng trễ, checkpoint hỗ trợ phục hồi. DStream là thế hệ RDD theo lô cũ đã ngừng phát triển, và bảo đảm đầu cuối còn phụ thuộc nguồn lẫn nơi ghi.

[Sources]
https://spark.apache.org/docs/3.5.8/structured-streaming-programming-guide.html

## Slide 16. MLlib học từ dữ liệu bán hàng (25 giây)

MLlib dùng cùng nền Spark để tạo đặc trưng, huấn luyện, đánh giá và áp dụng mô hình. Trước khi học phải tách train, validation và test; chỉ học tham số từ tập train, chọn bằng validation rồi đánh giá ngoài tập đã học. Bảng minh họa bốn nhu cầu bán hàng; spark.ml là API chính, fit học tham số và transform áp dụng biến đổi, chưa có mô hình nào được chạy trong demo này.

[Sources]
https://spark.apache.org/docs/3.5.8/ml-guide.html

## Slide 17. GraphX mô hình hóa quan hệ (25 giây)

Đồ thị thuộc tính gắn thông tin với đỉnh và cạnh có hướng; trong bán hàng có thể mô hình hóa quan hệ khách và sản phẩm. Trọng số A–B–C minh họa cách Pregel truyền cập nhật khoảng cách, từ (0,∞,∞) sang (0,1,5) rồi (0,1,3), vì 1 cộng 2 nhỏ hơn 5. PageRank và thành phần liên thông phục vụ những phân tích quan hệ khác; GraphX được trình bày bằng API Scala trên JVM, không thuộc demo PySpark.

[Sources]
https://spark.apache.org/docs/3.5.8/graphx-programming-guide.html

## Slide 18. Báo cáo chỉ dùng một phần của Spark (20 giây)

Sơ đồ lặp lại hệ sinh thái nhưng chỉ tô xanh những thành phần báo cáo thực sự dùng. Core, DataFrame/SQL, Catalyst/AQE, cache, đọc CSV và ghi Parquet tạo thành phạm vi đã triển khai; Streaming, MLlib, GraphX màu xám là hướng mở rộng. Từ đây người trình bày ứng dụng sẽ theo từng bước của Northwind thay vì xem ảnh màn hình ngay.

**Bàn giao:** Nguyễn Ngọc Tuấn bàn giao cho Nguyễn Công Trí trước slide 19.

[Sources]
https://spark.apache.org/docs/3.5.8/

## Slide 19. Báo cáo bán hàng cần số liệu đáng tin (20 giây)

Đặt mình vào vai người quản lý muốn biết bán được bao nhiêu, cho ai, khi nào và mặt hàng nào nổi bật. Phạm vi là quốc gia khách hàng France, ngày đặt đơn trong khoảng 01/01 đến 31/12/1997 và Top 5 sản phẩm, không dùng quốc gia giao hàng. Bốn tệp rời phải được ghép đúng quan hệ và đếm phân biệt để tránh sai chỉ số.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.
Báo cáo gốc, `data/monthly.csv`, `data/top_products.csv`, `data/formatted_plan.txt`; không dùng ảnh cũ như bằng chứng của lần demo mới.

## Slide 20. Bốn bảng mô tả dữ liệu Northwind (25 giây)

Northwind là bộ dữ liệu mẫu của Microsoft, với bốn bảng có 91, 830, 2.155 và 77 dòng tương ứng. Đi theo CustomerID, OrderID, ProductID để thấy một đơn có nhiều chi tiết, mỗi chi tiết lưu giá và chiết khấu lịch sử. Giai đoạn dữ liệu là 1996–1998, còn đơn vị tiền chưa xác định nên không tự gắn ký hiệu tiền tệ.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.
Báo cáo gốc, `data/monthly.csv`, `data/top_products.csv`, `data/formatted_plan.txt`; không dùng ảnh cũ như bằng chứng của lần demo mới.

## Slide 21. Sáu bước biến dữ liệu thành báo cáo (25 giây)

Đi theo một đường từ đọc bốn CSV đến chuẩn hóa, ghép sales, lọc, tổng hợp và xuất báo cáo. Đọc schema, ép kiểu ngày/giá/lượng, kiểm tra miền giá trị và khóa, loại bản trùng hợp lệ và cách ly xung đột/dòng sai cùng nguyên nhân; không tự sửa dữ liệu lỗi để vừa báo cáo. Bảng sales giữ mức một mặt hàng trong một đơn với 2.155 dòng, rồi cùng bộ lọc tạo KPI, tháng, Top và tệp CSV/JSON/Parquet.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.
Báo cáo gốc, `data/monthly.csv`, `data/top_products.csv`, `data/formatted_plan.txt`; không dùng ảnh cũ như bằng chứng của lần demo mới.

## Slide 22. Mỗi bước có một cơ chế Spark hỗ trợ (25 giây)

Schema giữ kiểu đúng, BroadcastHashJoin đưa bản sao bảng nhỏ tới các executor để tránh shuffle bảng lớn khi phù hợp. Cache sales thể hiện bằng InMemoryTableScan giúp các bộ lọc sau không phải đọc và ghép lại; HashAggregate/Exchange tổng hợp có shuffle, AQEShuffleRead phản ánh điều chỉnh AQE. Những toán tử này có trong plan đã lưu của lần chạy local[4] trên Windows, quan sát qua explain hoặc Spark UI, chưa phải phép đo tăng tốc mới.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.
Báo cáo gốc, `data/monthly.csv`, `data/top_products.csv`, `data/formatted_plan.txt`; không dùng ảnh cũ như bằng chứng của lần demo mới.

## Slide 23. Giá bán lịch sử quyết định doanh thu (30 giây)

Đơn 10450 của Victuailles en stock tại France ngày 19/02/1997 có hai dòng: Ikura tạo 396,8 và Tourtière tạo 28,32, tổng 425,12. Phải dùng UnitPrice ở chi tiết đơn tại thời điểm mua, không thay bằng giá danh mục hiện tại. Một đơn có nhiều dòng nên countDistinct đếm đơn/khách, còn công thức doanh thu được áp dụng cho cả 2.155 chi tiết.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.
Báo cáo gốc, `data/monthly.csv`, `data/top_products.csv`, `data/formatted_plan.txt`; không dùng ảnh cũ như bằng chứng của lần demo mới.

## Slide 24. Kết quả thay đổi theo phạm vi báo cáo (30 giây)

So sánh bốn chỉ số France 1997 với toàn bộ dữ liệu để thấy bộ lọc chỉ chọn một phạm vi, không thay định nghĩa chỉ số. France có 45.263,3825 doanh thu, 39 đơn, 9 khách, 1.807 đơn vị hàng; toàn bộ là 1.265.793,0395, 830, 89 và 51.317, trong khi 91 khách nguồn không phải ai cũng có giao dịch. Tháng 12 cao nhất 7.365,36 và Carnarvon Tigers dẫn Top 5 với 7.456,25, lượng 128; biểu đồ sẽ được xem trong demo.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.
Báo cáo gốc, `data/monthly.csv`, `data/top_products.csv`, `data/formatted_plan.txt`; không dùng ảnh cũ như bằng chứng của lần demo mới.

## Slide 25. Đối chiếu kết quả trước khi xem demo (25 giây)

Giải thích vì sao có thể tin báo cáo: số dòng giữ đúng khi ghép, DataFrame/SQL khớp nhau, tính độc lập và đọc lại tệp cho cùng kết quả theo bằng chứng gốc. Chuyển sang demo bằng cách chọn France/1997/Top 5, bấm Phân tích, xem KPI và biểu đồ, mở tab Spark hoạt động rồi tải báo cáo. Repo hiện chỉ có bằng chứng và đầu ra, nên không khẳng định đã chạy lại ứng dụng trong phiên chỉnh slide; nếu môi trường demo chưa sẵn thì trình bày miệng các bước và không bật ảnh cũ.

**Bàn giao:** Nguyễn Công Trí dành tối đa 45 giây demo, rồi bàn giao cho Nguyễn Minh Thao trước slide 26.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.
Báo cáo gốc, `data/monthly.csv`, `data/top_products.csv`, `data/formatted_plan.txt`; không dùng ảnh cũ như bằng chứng của lần demo mới.

## Slide 26. Spark và Hadoop có thể bổ trợ nhau (25 giây)

Hadoop và Spark thường xuất hiện cùng nhau nhưng tên Hadoop bao trùm cả hạ tầng lẫn MapReduce. Trong sơ đồ, MapReduce nằm trong hệ Hadoop, còn Spark nằm ngoài và dùng được HDFS/YARN. Vì vậy phần so sánh tiếp theo đặt hai bộ máy tính toán cạnh nhau, không coi Spark thay toàn bộ Hadoop.

[Sources]
https://hadoop.apache.org/docs/r3.4.0/

## Slide 27. Một bài toán có hai cách thực thi (30 giây)

Cùng thao tác lọc, nối và tổng hợp được tổ chức thành các job MapReduce với dữ liệu trung gian ghi đĩa. Spark mô tả DAG và có thể giữ sales trong cache để truy vấn đổi bộ lọc tái dùng phần đọc/ghép. Spark vẫn có I/O, shuffle và spill khi thiếu bộ nhớ, nên sơ đồ không có ý nghĩa khẳng định nhanh hơn một số lần cố định.

[Sources]
https://hadoop.apache.org/docs/r3.4.0/hadoop-mapreduce-client/hadoop-mapreduce-client-core/MapReduceTutorial.html

## Slide 28. Chọn engine theo tác vụ và tài nguyên (30 giây)

Đọc bảng từ mô hình và trung gian đến tác vụ lặp, API/thư viện, tài nguyên và tình huống phù hợp. Spark thuận cho tương tác, lặp, máy học hoặc luồng khi tài nguyên phù hợp; MapReduce có thể hợp lý với lô một lượt và mã/vận hành sẵn có. Khi cần lưu trữ và cấp tài nguyên Hadoop, có thể phối hợp HDFS + YARN + Spark; mọi so tốc độ phải cùng điều kiện đo.

[Sources]
https://spark.apache.org/docs/3.5.8/

## Slide 29. Thực nghiệm local chưa đủ để suy rộng (25 giây)

Bằng chứng hiện có giới hạn ở Northwind chạy local; chưa thử vượt RAM, cluster, tăng tốc, luồng thật hay mất node. collect quá lớn có thể làm driver tràn RAM, lệch khóa làm shuffle/task chậm, cache phải có unpersist và cơ chế trạng thái/phục hồi cần kiểm tra. Những giới hạn này quyết định phép thử tiếp theo, không phủ nhận vai trò của minh họa đã có.

[Sources]
https://spark.apache.org/docs/3.5.8/tuning.html

## Slide 30. Báo cáo cần dữ liệu và xử lý đúng (25 giây)

Kết lại bằng ba ý liên tiếp: mục tiêu và dữ liệu đáng tin, một engine Spark cho xử lý/truy vấn/thư viện, và Northwind nối bốn tệp với báo cáo có đối chiếu. Hướng tiếp theo là đo có kiểm soát trên dữ liệu lớn, thử cluster và phục hồi. Khi có bằng chứng vận hành, có thể mở rộng sang luồng và học máy.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.

## Slide 31. Cảm ơn thầy/cô và các bạn (15 giây)

Cảm ơn thầy/cô và các bạn, đồng thời chỉ rõ các tài liệu để tra cứu thêm. Mời trao đổi về định nghĩa chỉ số, cách ghép, lựa chọn công cụ hoặc phạm vi thực nghiệm.

[Sources]
Báo cáo nhóm `CSDL_BaoCao (1).pdf`; bản v35 ở `archive/v35-20261128/`.

## Chuẩn bị lệnh cho ví dụ Spark chung

Đây là mã tham khảo để chạy khi có môi trường Spark, không phải kết quả chạy mới trong phiên thiết kế slide.

```python
from pyspark.sql import SparkSession, functions as F
spark = SparkSession.builder.master("local[4]").getOrCreate()
rows = [("France", 2, 20), ("France", 4, 10), ("Germany", 3, 10)]
sales = spark.createDataFrame(rows, ["Country", "Quantity", "Price"])
sales = sales.withColumn("Amount", F.col("Quantity") * F.col("Price"))
api = sales.groupBy("Country").sum("Amount")
sales.createOrReplaceTempView("s")
q = spark.sql("SELECT Country, SUM(Amount) FROM s GROUP BY Country")
q.explain("formatted")
parts = [[("France", 40), ("Germany", 30)], [("France", 40)]]
pairs = spark.sparkContext.parallelize(parts, 2).flatMap(lambda p: p)
totals = pairs.reduceByKey(lambda a, b: a + b)
```

Kỳ vọng minh họa: France 80, Germany 30. Với CSV có header, cần thêm `option("header", True)`; lệnh rút gọn trên slide chỉ minh họa khai báo schema. Không tự thêm ảnh vào PDF hiện tại: chạy lại demo, chụp ảnh đúng bộ lọc rồi mới mở các frame `TODO-DEMO` và kiểm tra tổng trang.

Số 53 và hai điểm thư rác đã bỏ khỏi nội dung trình chiếu. Không dùng chúng trong lời nói trừ khi có dữ liệu và mục đích minh họa được xác nhận lại.
