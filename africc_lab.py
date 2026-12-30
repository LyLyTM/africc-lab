"""Kiểm chứng số học chính xác abstract arXiv:2612.46969 (AfriCC).

Chỉ dùng số liệu trong abstract chính thức; mọi kịch bản mẫu số là
minh họa, không phải số liệu gốc. Thư viện chuẩn thuần.
"""
from fractions import Fraction
import math

CONTRIBUTORS = 67
COUNTRIES = 18
URLS_SUPPLIED = 737
URLS_USED_AS_SEEDS = 686
INDEX_PAGES = 28_750_000          # 28.75M pages
SEED_DOCS_KEPT = 65_730           # AfriCC-Seed documents
NOVEL_DOC_SHARE = Fraction(991, 1000)   # 99.1% of dedup-surviving seed docs
SEED_TOKEN_SHARE = Fraction(2, 1000)    # 0.2% of all tokens
TOTAL_TOKENS = 17_630_000_000     # 17.63B Gemma-4 tokens
LANGUAGES = 254
TOP_LANGUAGES = 2                 # Afrikaans + Swahili, "nearly half"
LONG_TAIL_LANGUAGES = 203
LONG_TAIL_TOKEN_SHARE = Fraction(12, 1000)  # 1.2%
REVIEW_DOCS = 622                 # first 622 documents
REVIEW_LANGUAGES = 9
LABEL_CORRECT = Fraction(862, 1000)
WOULD_KEEP = Fraction(563, 1000)
FINEWEB2_LABEL = Fraction(754, 1000)
MADLAD_GLOTCC_LABEL_FLOOR = Fraction(92, 100)  # "more than 92%"
SOURCES = 6                       # AfriCC-Seed + 5 public corpora


def seed_use_rate():
    """686/737 URL được dùng làm seed; 51 URL bị loại, lý do không in."""
    return Fraction(URLS_USED_AS_SEEDS, URLS_SUPPLIED)


def urls_per_contributor():
    return Fraction(URLS_SUPPLIED, CONTRIBUTORS)


def kept_share_of_index():
    """65.730 doc giữ lại trên index 28,75 triệu trang."""
    return Fraction(SEED_DOCS_KEPT, INDEX_PAGES)


def index_pages_per_kept_doc():
    return Fraction(INDEX_PAGES, SEED_DOCS_KEPT)


def seed_tokens():
    """0,2% của 17,63 tỷ token: phần seed đóng góp vào corpus cuối."""
    return TOTAL_TOKENS * SEED_TOKEN_SHARE


def seed_tokens_per_doc_if_all_survive():
    """Nếu cả 65.730 doc đều qua khử trùng (số sống sót không in)."""
    return seed_tokens() / SEED_DOCS_KEPT


def long_tail_tokens():
    return TOTAL_TOKENS * LONG_TAIL_TOKEN_SHARE


def long_tail_tokens_per_language():
    return long_tail_tokens() / LONG_TAIL_LANGUAGES


def long_tail_language_share():
    return Fraction(LONG_TAIL_LANGUAGES, LANGUAGES)


def middle_languages():
    """254 - 2 ngôn ngữ đầu - 203 long-tail."""
    return LANGUAGES - TOP_LANGUAGES - LONG_TAIL_LANGUAGES


def top_vs_long_tail_per_language_ratio(top_share=Fraction(1, 2)):
    """Tỉ lệ token/ngôn ngữ: trung bình top-2 so với trung bình
    long-tail, với giả định minh họa top-2 đúng một nửa."""
    top_avg = top_share / TOP_LANGUAGES
    tail_avg = LONG_TAIL_TOKEN_SHARE / LONG_TAIL_LANGUAGES
    return top_avg / tail_avg


def implied_review_count(rate, n=REVIEW_DOCS):
    """Số nguyên duy nhất khớp tỉ lệ đã làm tròn 1 chữ số thập phân
    trên mẫu số 622, nếu có; None nếu không khớp."""
    matches = [k for k in range(n + 1)
               if round(100 * k / n, 1) == float(rate) * 100]
    return matches[0] if len(matches) == 1 else None


def keep_rate_among_correct():
    """350 doc được giữ / 536 doc nhãn đúng (số suy ra từ làm tròn)."""
    return Fraction(implied_review_count(WOULD_KEEP),
                    implied_review_count(LABEL_CORRECT))


def binomial_se(rate, n=REVIEW_DOCS):
    return math.sqrt(float(rate) * (1 - float(rate)) / n)


def error_rate_ratio():
    """Tỉ lệ nhãn sai FineWeb-2 (24,6%) so với trần sai của
    MADLAD-400/GlotCC-v1 (<8%): ít nhất gấp bao nhiêu lần."""
    fineweb_err = 1 - FINEWEB2_LABEL
    other_err_ceiling = 1 - MADLAD_GLOTCC_LABEL_FLOOR
    return fineweb_err / other_err_ceiling


def fineweb_share_two_group(other_label):
    """Minh họa hai nhóm: nếu review chỉ gồm FineWeb-2 (75,4%) và một
    nhóm còn lại đạt `other_label`, tỉ trọng FineWeb-2 trong review
    suy ra từ mức chung 86,2%. Mẫu số từng nguồn không in nên đây
    chỉ là kịch bản, không phải số gốc."""
    return (other_label - LABEL_CORRECT) / (other_label - FINEWEB2_LABEL)


def review_language_share():
    return Fraction(REVIEW_LANGUAGES, LANGUAGES)
