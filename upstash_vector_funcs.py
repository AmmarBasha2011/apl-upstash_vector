"""مولّد تلقائياً — مكتبة upstash_vector لـ APL.

مكتبة upstash_vector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية upstash_vector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UPSTASH_VECTOR_FUNCS = {
    "وبستاش_فيكتور_أنواع_احذف_نتيجة": "upstash_vector.types.DeleteResult",
    "وبستاش_فيكتور_أنواع_بيانات": "upstash_vector.types.Data",
    "وبستاش_فيكتور_أنواع_دينس_فهرس_معلومات": "upstash_vector.types.DenseIndexInfo",
    "وبستاش_فيكتور_أنواع_سبارس_فهرس_معلومات": "upstash_vector.types.SparseIndexInfo",
    "وبستاش_فيكتور_أنواع_سبارس_فيكتور": "upstash_vector.types.SparseVector",
    "وبستاش_فيكتور_أنواع_سوبورتس_إلى_قائمة": "upstash_vector.types.SupportsToList",
    "وبستاش_فيكتور_أنواع_سوبورتس_إلى_قائمة_توليست": "upstash_vector.types.SupportsToList.tolist",
    "وبستاش_فيكتور_أنواع_فوسيون_الجوريثم": "upstash_vector.types.FusionAlgorithm",
    "وبستاش_فيكتور_أنواع_فيتش_نتيجة": "upstash_vector.types.FetchResult",
    "وبستاش_فيكتور_أنواع_فيكتور": "upstash_vector.types.Vector",
    "وبستاش_فيكتور_أنواع_كويري_ريكويست": "upstash_vector.types.QueryRequest",
    "وبستاش_فيكتور_أنواع_كويري_نتيجة": "upstash_vector.types.QueryResult",
    "وبستاش_فيكتور_أنواع_كويري_نمط": "upstash_vector.types.QueryMode",
    "وبستاش_فيكتور_أنواع_مدى_نتيجة": "upstash_vector.types.RangeResult",
    "وبستاش_فيكتور_أنواع_معلومات_نتيجة": "upstash_vector.types.InfoResult",
    "وبستاش_فيكتور_أنواع_ميتاداتا_حدّث_نمط": "upstash_vector.types.MetadataUpdateMode",
    "وبستاش_فيكتور_أنواع_ناميسباك_معلومات": "upstash_vector.types.NamespaceInfo",
    "وبستاش_فيكتور_أنواع_ويغتينج_ستراتيجي": "upstash_vector.types.WeightingStrategy",
    "وبستاش_فيكتور_كلينت_اسينك_فهرس": "upstash_vector.client.AsyncIndex",
    "وبستاش_فيكتور_كلينت_اسينك_فهرس_فروم_ينف": "upstash_vector.client.AsyncIndex.from_env",
    "وبستاش_فيكتور_كلينت_فهرس": "upstash_vector.client.Index",
    "وبستاش_فيكتور_كلينت_فهرس_فروم_ينف": "upstash_vector.client.Index.from_env",
    "وبستاش_فيكتور_هتب_جينيرات_هيديرس": "upstash_vector.http.generate_headers",
    "وبستاش_فيكتور_هتب_يكسيكوت_ويث_باراميتيرس": "upstash_vector.http.execute_with_parameters",
    "وبستاش_فيكتور_هتب_يكسيكوت_ويث_باراميتيرس_اسينك": "upstash_vector.http.execute_with_parameters_async",
    "وبستاش_فيكتور_وتيلس_إلى_سبارس_فيكتور": "upstash_vector.utils.to_sparse_vector",
    "وبستاش_فيكتور_وتيلس_إلى_قائمة": "upstash_vector.utils.to_list",
    "وبستاش_فيكتور_وتيلس_تسلسل_إلى_فيكتورس": "upstash_vector.utils.sequence_to_vectors",
    "وبستاش_فيكتور_وتيلس_فيكتورس_إلى_بيلود": "upstash_vector.utils.vectors_to_payload",
    "وبستاش_فيكتور_وتيلس_كويري_ريكويستس_إلى_بيلود": "upstash_vector.utils.query_requests_to_payload",
    "وبستاش_فيكتور_يرورس_كلينت_خطأ": "upstash_vector.errors.ClientError",
    "وبستاش_فيكتور_يرورس_وبستاش_خطأ": "upstash_vector.errors.UpstashError",
}

UPSTASH_VECTOR_CONSTS = {
}

IMPORT_MODULES = ['upstash_vector', 'upstash_vector.client', 'upstash_vector.errors', 'upstash_vector.http', 'upstash_vector.types', 'upstash_vector.utils']
IMPORT_CHECK = r"(?<![\w.])(?:upstash_vector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UPSTASH_VECTOR_HELP = [
    "# upstash_vector - مكتبة upstash_vector للغة APL",
]

_UPSTASH_VECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _upstash_vector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UPSTASH_VECTOR_CONSTS:
        return UPSTASH_VECTOR_CONSTS[word]
    if word in UPSTASH_VECTOR_FUNCS:
        return UPSTASH_VECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UPSTASH_VECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UPSTASH_VECTOR_TOKEN.sub(_upstash_vector_replace, text)
