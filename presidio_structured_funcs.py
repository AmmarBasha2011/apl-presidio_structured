"""مولّد تلقائياً — مكتبة presidio_structured لـ APL.

مكتبة presidio_structured للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية presidio_structured، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PRESIDIO_STRUCTURED_FUNCS = {
    "بريسيديو_ستروكتوريد_إعداد_ستروكتوريد_اناليسيس_ستروكتوريد_اناليسيس": "presidio_structured.config.structured_analysis.StructuredAnalysis",
    "بريسيديو_ستروكتوريد_اناليسيس_بويلدير_اناليسيس_بويلدير": "presidio_structured.analysis_builder.AnalysisBuilder",
    "بريسيديو_ستروكتوريد_اناليسيس_بويلدير_اناليسيس_بويلدير_جينيرات_اناليسيس": "presidio_structured.analysis_builder.AnalysisBuilder.generate_analysis",
    "بريسيديو_ستروكتوريد_اناليسيس_بويلدير_بانداس_اناليسيس_بويلدير": "presidio_structured.analysis_builder.PandasAnalysisBuilder",
    "بريسيديو_ستروكتوريد_اناليسيس_بويلدير_بانداس_اناليسيس_بويلدير_جينيرات_اناليسيس": "presidio_structured.analysis_builder.PandasAnalysisBuilder.generate_analysis",
    "بريسيديو_ستروكتوريد_اناليسيس_بويلدير_تابولار_اناليسيس_بويلدير": "presidio_structured.analysis_builder.TabularAnalysisBuilder",
    "بريسيديو_ستروكتوريد_اناليسيس_بويلدير_جسون_اناليسيس_بويلدير": "presidio_structured.analysis_builder.JsonAnalysisBuilder",
    "بريسيديو_ستروكتوريد_اناليسيس_بويلدير_جسون_اناليسيس_بويلدير_جينيرات_اناليسيس": "presidio_structured.analysis_builder.JsonAnalysisBuilder.generate_analysis",
    "بريسيديو_ستروكتوريد_بيانات_بيانات_بروسيسورس_بانداس_بيانات_بروسيسور": "presidio_structured.data.data_processors.PandasDataProcessor",
    "بريسيديو_ستروكتوريد_بيانات_بيانات_بروسيسورس_بيانات_بروسيسور_أساس": "presidio_structured.data.data_processors.DataProcessorBase",
    "بريسيديو_ستروكتوريد_بيانات_بيانات_بروسيسورس_بيانات_بروسيسور_أساس_وبيرات": "presidio_structured.data.data_processors.DataProcessorBase.operate",
    "بريسيديو_ستروكتوريد_بيانات_بيانات_بروسيسورس_جسون_بيانات_بروسيسور": "presidio_structured.data.data_processors.JsonDataProcessor",
    "بريسيديو_ستروكتوريد_بيانات_بيانات_ريدير_جسون_ريدير": "presidio_structured.data.data_reader.JsonReader",
    "بريسيديو_ستروكتوريد_بيانات_بيانات_ريدير_جسون_ريدير_اقرأ": "presidio_structured.data.data_reader.JsonReader.read",
    "بريسيديو_ستروكتوريد_بيانات_بيانات_ريدير_ريدير_أساس": "presidio_structured.data.data_reader.ReaderBase",
    "بريسيديو_ستروكتوريد_بيانات_بيانات_ريدير_ريدير_أساس_اقرأ": "presidio_structured.data.data_reader.ReaderBase.read",
    "بريسيديو_ستروكتوريد_بيانات_بيانات_ريدير_كسف_ريدير": "presidio_structured.data.data_reader.CsvReader",
    "بريسيديو_ستروكتوريد_بيانات_بيانات_ريدير_كسف_ريدير_اقرأ": "presidio_structured.data.data_reader.CsvReader.read",
    "بريسيديو_ستروكتوريد_ستروكتوريد_ينجين_ستروكتوريد_ينجين": "presidio_structured.structured_engine.StructuredEngine",
    "بريسيديو_ستروكتوريد_ستروكتوريد_ينجين_ستروكتوريد_ينجين_انونيميز": "presidio_structured.structured_engine.StructuredEngine.anonymize",
}

PRESIDIO_STRUCTURED_CONSTS = {
    "بريسيديو_ستروكتوريد_اناليسيس_بويلدير_NON_PII_ينتيتي_TYPE": "presidio_structured.analysis_builder.NON_PII_ENTITY_TYPE",
    "بريسيديو_ستروكتوريد_ستروكتوريد_ينجين_افتراضي": "presidio_structured.structured_engine.DEFAULT",
}

IMPORT_MODULES = ['presidio_structured', 'presidio_structured.analysis_builder', 'presidio_structured.config.structured_analysis', 'presidio_structured.data.data_processors', 'presidio_structured.data.data_reader', 'presidio_structured.structured_engine']
IMPORT_CHECK = r"(?<![\w.])(?:presidio_structured)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PRESIDIO_STRUCTURED_HELP = [
    "# presidio_structured - مكتبة presidio_structured للغة APL",
]

_PRESIDIO_STRUCTURED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _presidio_structured_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PRESIDIO_STRUCTURED_CONSTS:
        return PRESIDIO_STRUCTURED_CONSTS[word]
    if word in PRESIDIO_STRUCTURED_FUNCS:
        return PRESIDIO_STRUCTURED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PRESIDIO_STRUCTURED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PRESIDIO_STRUCTURED_TOKEN.sub(_presidio_structured_replace, text)
