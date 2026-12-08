"""مولّد تلقائياً — مكتبة scikit_bio لـ APL.

مكتبة skbio للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية skbio، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCIKIT_BIO_FUNCS = {
    "سكبيو_إحصاءات_بوير_بيريد_سوبسامبليس": "skbio.stats.power.paired_subsamples",
    "سكبيو_إحصاءات_بوير_سوبسامبل_بوير": "skbio.stats.power.subsample_power",
    "سكبيو_إحصاءات_بوير_سوبسامبل_بيريد_بوير": "skbio.stats.power.subsample_paired_power",
    "سكبيو_إحصاءات_بوير_كونفيدينك_باوند": "skbio.stats.power.confidence_bound",
    "سكبيو_إحصاءات_جرادينت_أول_فرق_جرادينت_ANOVA": "skbio.stats.gradient.FirstDifferenceGradientANOVA",
    "سكبيو_إحصاءات_جرادينت_تراجيكتوري_جرادينت_ANOVA": "skbio.stats.gradient.TrajectoryGradientANOVA",
    "سكبيو_إحصاءات_جرادينت_جرادينت_ANOVA": "skbio.stats.gradient.GradientANOVA",
    "سكبيو_إحصاءات_جرادينت_جرادينت_ANOVA_جلب_تراجيكتوريس": "skbio.stats.gradient.GradientANOVA.get_trajectories",
    "سكبيو_إحصاءات_جرادينت_جرادينت_ANOVA_ريسولتس": "skbio.stats.gradient.GradientANOVAResults",
    "سكبيو_إحصاءات_جرادينت_جرادينت_ANOVA_ريسولتس_إلى_فيليس": "skbio.stats.gradient.GradientANOVAResults.to_files",
    "سكبيو_إحصاءات_جرادينت_جمّع_ريسولتس": "skbio.stats.gradient.GroupResults",
    "سكبيو_إحصاءات_جرادينت_جمّع_ريسولتس_إلى_فيليس": "skbio.stats.gradient.GroupResults.to_files",
    "سكبيو_إحصاءات_جرادينت_كاتيجوري_ريسولتس": "skbio.stats.gradient.CategoryResults",
    "سكبيو_إحصاءات_جرادينت_كاتيجوري_ريسولتس_إلى_فيليس": "skbio.stats.gradient.CategoryResults.to_files",
    "سكبيو_إحصاءات_جرادينت_متوسط_جرادينت_ANOVA": "skbio.stats.gradient.AverageGradientANOVA",
    "سكبيو_إحصاءات_جرادينت_نافذة_فرق_جرادينت_ANOVA": "skbio.stats.gradient.WindowDifferenceGradientANOVA",
    "سكبيو_تسلسل_ترانسيتيون_تن_93": "skbio.sequence.transition.tn93",
    "سكبيو_تسلسل_ترانسيتيون_جك_69": "skbio.sequence.transition.jc69",
    "سكبيو_تسلسل_ترانسيتيون_ف_81": "skbio.sequence.transition.f81",
    "سكبيو_تسلسل_ترانسيتيون_ك_2_ب": "skbio.sequence.transition.k2p",
    "سكبيو_تسلسل_ترانسيتيون_هكي_85": "skbio.sequence.transition.hky85",
    "سكبيو_تسلسل_ديستانك_بارالين": "skbio.sequence.distance.paralin",
    "سكبيو_تسلسل_ديستانك_بديست": "skbio.sequence.distance.pdist",
    "سكبيو_تسلسل_ديستانك_تن_93": "skbio.sequence.distance.tn93",
    "سكبيو_تسلسل_ديستانك_جك_69": "skbio.sequence.distance.jc69",
    "سكبيو_تسلسل_ديستانك_جك_69_كوريكت": "skbio.sequence.distance.jc69_correct",
    "سكبيو_تسلسل_ديستانك_ف_81": "skbio.sequence.distance.f81",
    "سكبيو_تسلسل_ديستانك_ف_84": "skbio.sequence.distance.f84",
    "سكبيو_تسلسل_ديستانك_ك_2_ب": "skbio.sequence.distance.k2p",
    "سكبيو_تسلسل_ديستانك_كمير_ديستانك": "skbio.sequence.distance.kmer_distance",
    "سكبيو_تسلسل_ديستانك_لوجديت": "skbio.sequence.distance.logdet",
    "سكبيو_تسلسل_ديستانك_هامينج": "skbio.sequence.distance.hamming",
    "سكبيو_ميتاداتا_أساس_هل_يد_هيدير": "skbio.metadata.base.is_id_header",
    "سكبيو_ميتاداتا_ميسينج_سيريس_يكستراكت_ميسينج": "skbio.metadata.missing.series_extract_missing",
    "سكبيو_ميتاداتا_ميسينج_سيريس_ينكود_ميسينج": "skbio.metadata.missing.series_encode_missing",
    "سكبيو_ميتاداتا_يو_ميتاداتا_ريدير": "skbio.metadata.io.MetadataReader",
    "سكبيو_ميتاداتا_يو_ميتاداتا_ريدير_اقرأ": "skbio.metadata.io.MetadataReader.read",
    "سكبيو_ميتاداتا_يو_ميتاداتا_ملف_خطأ": "skbio.metadata.io.MetadataFileError",
    "سكبيو_ميتاداتا_يو_ميتاداتا_وريتير": "skbio.metadata.io.MetadataWriter",
    "سكبيو_ميتاداتا_يو_ميتاداتا_وريتير_اكتب": "skbio.metadata.io.MetadataWriter.write",
    "سكبيو_وركفلو_ريكويريس": "skbio.workflow.requires",
    "سكبيو_وركفلو_ميثود": "skbio.workflow.method",
    "سكبيو_وركفلو_نوت_لاشيء": "skbio.workflow.NotNone",
    "سكبيو_وركفلو_نوت_يكسيكوتيد": "skbio.workflow.NotExecuted",
    "سكبيو_وركفلو_وركفلو": "skbio.workflow.Workflow",
    "سكبيو_وركفلو_وركفلو_ينيتياليز_حالة": "skbio.workflow.Workflow.initialize_state",
    "سكبيو_وركفلو_يكسيستس": "skbio.workflow.Exists",
    "سكبيو_يو_ديسكريبتورس_اقرأ": "skbio.io.descriptors.Read",
    "سكبيو_يو_ديسكريبتورس_اكتب": "skbio.io.descriptors.Write",
    "سكبيو_يو_ريجيستري_IO_ريجيستري": "skbio.io.registry.IORegistry",
    "سكبيو_يو_ريجيستري_IO_ريجيستري_أضف_فورمات": "skbio.io.registry.IORegistry.add_format",
    "سكبيو_يو_ريجيستري_IO_ريجيستري_إنشاء_فورمات": "skbio.io.registry.IORegistry.create_format",
    "سكبيو_يو_ريجيستري_IO_ريجيستري_احذف_فورمات": "skbio.io.registry.IORegistry.remove_format",
    "سكبيو_يو_ريجيستري_IO_ريجيستري_اقرأ": "skbio.io.registry.IORegistry.read",
    "سكبيو_يو_ريجيستري_IO_ريجيستري_اكتب": "skbio.io.registry.IORegistry.write",
    "سكبيو_يو_ريجيستري_IO_ريجيستري_جلب_ريدير": "skbio.io.registry.IORegistry.get_reader",
    "سكبيو_يو_ريجيستري_IO_ريجيستري_جلب_سنيفير": "skbio.io.registry.IORegistry.get_sniffer",
    "سكبيو_يو_ريجيستري_IO_ريجيستري_جلب_وريتير": "skbio.io.registry.IORegistry.get_writer",
    "سكبيو_يو_ريجيستري_IO_ريجيستري_سنيف": "skbio.io.registry.IORegistry.sniff",
    "سكبيو_يو_ريجيستري_IO_ريجيستري_قائمة_اقرأ_فورماتس": "skbio.io.registry.IORegistry.list_read_formats",
    "سكبيو_يو_ريجيستري_IO_ريجيستري_قائمة_اكتب_فورماتس": "skbio.io.registry.IORegistry.list_write_formats",
    "سكبيو_يو_ريجيستري_فورمات": "skbio.io.registry.Format",
    "سكبيو_يو_ريجيستري_فورمات_ريدير": "skbio.io.registry.Format.reader",
    "سكبيو_يو_ريجيستري_فورمات_سنيفير": "skbio.io.registry.Format.sniffer",
    "سكبيو_يو_ريجيستري_فورمات_وريتير": "skbio.io.registry.Format.writer",
    "سكبيو_يو_وتيل_افتح": "skbio.io.util.open",
    "سكبيو_يو_وتيل_افتح_فيليس": "skbio.io.util.open_files",
    "سكبيو_يو_وتيل_افتح_ملف": "skbio.io.util.open_file",
}

SCIKIT_BIO_CONSTS = {
    "سكبيو_تسلسل_ترانسيتيون_TYPE_تشيكينج": "skbio.sequence.transition.TYPE_CHECKING",
    "سكبيو_تسلسل_ديستانك_TYPE_تشيكينج": "skbio.sequence.distance.TYPE_CHECKING",
    "سكبيو_ميتاداتا_أساس_فورماتيد_ID_هيديرس": "skbio.metadata.base.FORMATTED_ID_HEADERS",
    "سكبيو_ميتاداتا_ميسينج_افتراضي_ميسينج": "skbio.metadata.missing.DEFAULT_MISSING",
    "سكبيو_ميتاداتا_يو_افتراضي_ميسينج": "skbio.metadata.io.DEFAULT_MISSING",
    "سكبيو_ميتاداتا_يو_فورماتيد_ID_هيديرس": "skbio.metadata.io.FORMATTED_ID_HEADERS",
}

IMPORT_MODULES = ['skbio', 'skbio.io.descriptors', 'skbio.io.registry', 'skbio.io.util', 'skbio.metadata.base', 'skbio.metadata.io', 'skbio.metadata.missing', 'skbio.sequence.distance', 'skbio.sequence.transition', 'skbio.stats.gradient', 'skbio.stats.power', 'skbio.workflow']
IMPORT_CHECK = r"(?<![\w.])(?:skbio)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCIKIT_BIO_HELP = [
    "# scikit_bio - مكتبة skbio للغة APL",
]

_SCIKIT_BIO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scikit_bio_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCIKIT_BIO_CONSTS:
        return SCIKIT_BIO_CONSTS[word]
    if word in SCIKIT_BIO_FUNCS:
        return SCIKIT_BIO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCIKIT_BIO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCIKIT_BIO_TOKEN.sub(_scikit_bio_replace, text)
