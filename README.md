# africc-lab

Kiểm chứng số học chính xác (phân số `Fraction`, thư viện chuẩn thuần)
abstract arXiv:2612.46969 — *AfriCC: A Community-Seeded,
Quality-Filtered Common Crawl Corpus for 254 African Languages*
(Idris Abdulmumin và cộng sự, nộp 29/12/2026). Chỉ đọc abstract
chính thức, không chạy hệ thống gốc.

## Abstract nói gì

67 người đóng góp từ 18 nước cấp 737 URL; Common Crawl dùng 686 URL
làm seed, trả index 28,75 triệu trang trên các host được seed liên
kết tới. Lọc metadata URL, gắn nhãn bằng AfroLID + GlotLID + ngôn ngữ
ghi cho site seed, giữ 65.730 doc (AfriCC-Seed). 99,1% doc seed sống
sót khử trùng không khớp doc nào trong năm corpus web công khai,
nhưng chúng chỉ chiếm 0,2% token; vài ngôn ngữ seed hiếm không cho
doc nào. AfriCC-Seed được gộp với phần châu Phi của FineWeb-2,
MADLAD-400, HPLT-v2, WURA, GlotCC-v1, cả sáu nguồn qua một GlotLID
re-check, một cleaner, một khử trùng chéo nguồn. Kết quả AfriCC:
17,63 tỷ token Gemma-4, 254 ngôn ngữ/biến thể châu Phi, nhưng lệch
mạnh — Afrikaans + Swahili gần một nửa token, 203 ngôn ngữ long-tail
chỉ 1,2%. Review người bản ngữ phủ 622 doc đầu, 9 ngôn ngữ: nhãn
ngôn ngữ đúng 86,2% nhưng reviewer chỉ giữ 56,3%. Nhãn đúng theo
nguồn: FineWeb-2 (nguồn lớn nhất) 75,4%, MADLAD-400 và GlotCC-v1
trên 92%.

## Phát hiện kiểm chứng

- **Seed đóng góp mới theo doc, nhỏ theo token**: 99,1% doc seed sống
  sót khử trùng là mới so với năm corpus, nhưng seed chỉ 0,2% token
  = 35,26 triệu trong 17,63 tỷ; 99,8% token đến từ năm corpus sẵn
  có. Nếu cả 65.730 doc sống sót, trung bình 536 token/doc — số doc
  sống sót khử trùng không in nên không tách được "doc ngắn" khỏi
  "ít doc sống sót".
- **Phễu seed rất hẹp**: 686/737 URL được dùng (93,08%; 51 URL bị
  loại không rõ lý do), index 28,75 triệu trang rút còn 65.730 doc
  = 0,2286% index, tức 437 trang index cho mỗi doc giữ lại. Ngưỡng
  lọc URL/LID không in.
- **254 ngôn ngữ nhưng long-tail gần như tượng trưng**: 203/254 ngôn
  ngữ (79,92%) chia nhau 1,2% token = 211,56 triệu, trung bình
  ~1,04 triệu token/ngôn ngữ. Minh họa top-2 đúng một nửa: token
  trên mỗi ngôn ngữ của Afrikaans/Swahili gấp ~4.229 lần trung bình
  long-tail. Nhóm giữa còn 49 ngôn ngữ; phân bố từng ngôn ngữ không
  in, và vài ngôn ngữ seed hiếm cho 0 doc (số lượng không in) nên độ
  phủ seed thật không đọc được.
- **Nhãn đúng ≠ đáng giữ**: 86,2% nhãn đúng nhưng chỉ 56,3% được giữ,
  chênh 29,9 điểm. Trên mẫu số 622, hai tỉ lệ khớp duy nhất 536 và
  350 doc; tỉ lệ giữ trong số nhãn đúng là 350/536 = 65,30%. Chất
  lượng nội dung, không phải nhãn, là nút thắt lớn hơn — mà tiêu chí
  giữ/loại không in trong abstract.
- **Review không đại diện**: "622 doc đầu" không phải mẫu ngẫu nhiên,
  chỉ 9/254 ngôn ngữ (3,54%), mẫu số từng nguồn không in. SE nhị thức
  ~1,38 điểm cho nhãn đúng chỉ có nghĩa nếu mẫu ngẫu nhiên — điều
  abstract không khẳng định.
- **Nguồn lớn nhất kém nhất**: FineWeb-2 nhãn đúng 75,4% so với trên
  92% của MADLAD-400/GlotCC-v1 — tỉ lệ nhãn sai 24,6% so với dưới 8%,
  gấp trên 3,075 lần. Minh họa hai nhóm: mức chung 86,2% suy ra
  FineWeb-2 chiếm 34,94% mẫu review nếu nhóm còn lại đúng 92%, hoặc
  56,10% nếu nhóm còn lại 100%; tỉ trọng token từng nguồn không in
  nên không suy được chất lượng toàn corpus từ review.
- **Một bộ lọc chung, lỗi có thể tương quan**: cả sáu nguồn qua cùng
  một GlotLID re-check, trong khi GlotLID cũng là một trong hai LID
  gắn nhãn seed — re-check không độc lập với bước gắn nhãn ban đầu.
  Token đếm bằng tokenizer Gemma-4 nên con số 17,63 tỷ gắn với một
  tokenizer cụ thể.

## Chạy

```bash
python3 benchmark.py
python3 -m unittest test_africc_lab.py -v
```

## English summary

Exact-arithmetic audit of the arXiv:2612.46969 abstract (AfriCC).
The community seed is 99.1% novel by document but only 0.2% of the
17.63B tokens; 203 of 254 languages share 1.2% of tokens; native
review of the first 622 documents (9 languages) finds 86.2% correct
labels but only 56.3% worth keeping; the largest source, FineWeb-2,
has the worst label accuracy (75.4% vs >92%). Standard library only.
