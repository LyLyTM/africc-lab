"""In 6 bảng kiểm chứng abstract arXiv:2612.46969."""
from fractions import Fraction

import africc_lab as lab


def pct(fr):
    return f"{float(fr) * 100:.2f}%"


print("== 1. Seed cộng đồng ==")
print(f"{lab.CONTRIBUTORS} người/{lab.COUNTRIES} nước cấp {lab.URLS_SUPPLIED} URL "
      f"({float(lab.urls_per_contributor()):.1f} URL/người), Common Crawl dùng "
      f"{lab.URLS_USED_AS_SEEDS} = {pct(lab.seed_use_rate())}; "
      f"{lab.URLS_SUPPLIED - lab.URLS_USED_AS_SEEDS} URL bị loại, lý do không in")
print(f"index {lab.INDEX_PAGES:,} trang -> giữ {lab.SEED_DOCS_KEPT:,} doc "
      f"= {pct(lab.kept_share_of_index())} index, "
      f"{float(lab.index_pages_per_kept_doc()):.1f} trang index/doc giữ lại")

print("\n== 2. Mới theo doc, nhỏ theo token ==")
print(f"{pct(lab.NOVEL_DOC_SHARE)} doc seed sống sót khử trùng không khớp 5 corpus "
      f"công khai, nhưng seed chỉ {pct(lab.SEED_TOKEN_SHARE)} token "
      f"= {float(lab.seed_tokens()):,.0f} token; 99,80% token đến từ 5 corpus sẵn có")
print(f"nếu cả {lab.SEED_DOCS_KEPT:,} doc sống sót: "
      f"{float(lab.seed_tokens_per_doc_if_all_survive()):.0f} token/doc; "
      "số doc sống sót khử trùng không in")
print("một số ngôn ngữ seed hiếm cho 0 doc; số lượng không in")

print("\n== 3. Lệch 254 ngôn ngữ ==")
print(f"Afrikaans + Swahili gần một nửa {lab.TOTAL_TOKENS:,} token; "
      f"{lab.LONG_TAIL_LANGUAGES} long-tail = {pct(lab.long_tail_language_share())} "
      f"số ngôn ngữ nhưng {pct(lab.LONG_TAIL_TOKEN_SHARE)} token "
      f"= {float(lab.long_tail_tokens()):,.0f} token, "
      f"{float(lab.long_tail_tokens_per_language()):,.0f} token/ngôn ngữ")
print(f"nhóm giữa {lab.middle_languages()} ngôn ngữ; minh họa top-2 đúng 50%: "
      f"token/ngôn ngữ top-2 gấp {float(lab.top_vs_long_tail_per_language_ratio()):,.0f}x "
      "trung bình long-tail")

print("\n== 4. Review người bản ngữ: 622 doc đầu, 9 ngôn ngữ ==")
print(f"phủ {lab.REVIEW_LANGUAGES}/{lab.LANGUAGES} ngôn ngữ "
      f"= {pct(lab.review_language_share())}; 'first 622' không phải mẫu ngẫu nhiên")
print(f"nhãn đúng {pct(lab.LABEL_CORRECT)} -> {lab.implied_review_count(lab.LABEL_CORRECT)}"
      f"/{lab.REVIEW_DOCS} doc (SE ~{lab.binomial_se(lab.LABEL_CORRECT) * 100:.2f} điểm "
      "nếu ngẫu nhiên); được giữ "
      f"{pct(lab.WOULD_KEEP)} -> {lab.implied_review_count(lab.WOULD_KEEP)} doc")
print(f"chênh {float(lab.LABEL_CORRECT - lab.WOULD_KEEP) * 100:.1f} điểm: nhãn đúng "
      f"nhưng không giữ; tỉ lệ giữ trong số nhãn đúng "
      f"{pct(lab.keep_rate_among_correct())}")

print("\n== 5. Chất lượng theo nguồn ==")
print(f"FineWeb-2 (nguồn lớn nhất) nhãn đúng {pct(lab.FINEWEB2_LABEL)} vs "
      f"MADLAD-400/GlotCC-v1 >{pct(lab.MADLAD_GLOTCC_LABEL_FLOOR)}: "
      f"tỉ lệ nhãn sai gấp >{float(lab.error_rate_ratio()):.3f}x")
for other in (Fraction(92, 100), Fraction(96, 100), Fraction(1)):
    print(f"  minh họa hai nhóm, nhóm còn lại {pct(other)}: FineWeb-2 chiếm "
          f"{pct(lab.fineweb_share_two_group(other))} mẫu review")
print("mẫu số review từng nguồn và tỉ trọng token từng nguồn không in; "
      "HPLT-v2/WURA/Seed không có số riêng")

print("\n== 6. Một bộ lọc chung ==")
print(f"{lab.SOURCES} nguồn qua cùng một GlotLID re-check + một cleaner + "
      "một khử trùng chéo; GlotLID cũng là một trong hai LID gắn nhãn seed "
      "nên lỗi LID có thể tương quan, không độc lập")
print("token đếm bằng tokenizer Gemma-4; số doc cuối, phân bố độ dài, "
      "ngưỡng lọc URL/LID không in trong abstract")
