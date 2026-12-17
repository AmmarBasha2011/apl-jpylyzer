"""مولّد تلقائياً — مكتبة jpylyzer لـ APL.

مكتبة jpylyzer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jpylyzer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JPYLYZER_FUNCS = {
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور": "jpylyzer.boxvalidator.BoxValidator",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_أضف_تشاراكتيريستيك": "jpylyzer.boxvalidator.BoxValidator.addCharacteristic",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_أضف_وارنينج": "jpylyzer.boxvalidator.BoxValidator.addWarning",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_تيست_فور": "jpylyzer.boxvalidator.BoxValidator.testFor",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات": "jpylyzer.boxvalidator.BoxValidator.validate",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_JP2": "jpylyzer.boxvalidator.BoxValidator.validate_JP2",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_باليت_بوكس": "jpylyzer.boxvalidator.BoxValidator.validate_paletteBox",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_بت": "jpylyzer.boxvalidator.BoxValidator.validate_ppt",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_برف": "jpylyzer.boxvalidator.BoxValidator.validate_prf",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_بلت": "jpylyzer.boxvalidator.BoxValidator.validate_plt",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_بلم": "jpylyzer.boxvalidator.BoxValidator.validate_plm",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_بم": "jpylyzer.boxvalidator.BoxValidator.validate_ppm",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_بوك": "jpylyzer.boxvalidator.BoxValidator.validate_poc",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_بيتس_بير_كومبونينت_بوكس": "jpylyzer.boxvalidator.BoxValidator.validate_bitsPerComponentBox",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_تشانيل_ديفينيتيون_بوكس": "jpylyzer.boxvalidator.BoxValidator.validate_channelDefinitionBox",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_تلم": "jpylyzer.boxvalidator.BoxValidator.validate_tlm",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_تيل_جزء": "jpylyzer.boxvalidator.BoxValidator.validate_tilePart",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_جب_2_هيدير_بوكس": "jpylyzer.boxvalidator.BoxValidator.validate_jp2HeaderBox",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_ديسبلي_ريسولوتيون_بوكس": "jpylyzer.boxvalidator.BoxValidator.validate_displayResolutionBox",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_رجن": "jpylyzer.boxvalidator.BoxValidator.validate_rgn",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_ريسولوتيون_بوكس": "jpylyzer.boxvalidator.BoxValidator.validate_resolutionBox",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_سوت": "jpylyzer.boxvalidator.BoxValidator.validate_sot",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_سيجناتور_بوكس": "jpylyzer.boxvalidator.BoxValidator.validate_signatureBox",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_سيز": "jpylyzer.boxvalidator.BoxValidator.validate_siz",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_قك": "jpylyzer.boxvalidator.BoxValidator.validate_qcc",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_قكد": "jpylyzer.boxvalidator.BoxValidator.validate_qcd",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_كاب": "jpylyzer.boxvalidator.BoxValidator.validate_cap",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_كابتور_ريسولوتيون_بوكس": "jpylyzer.boxvalidator.BoxValidator.validate_captureResolutionBox",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_كبف": "jpylyzer.boxvalidator.BoxValidator.validate_cpf",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_كرج": "jpylyzer.boxvalidator.BoxValidator.validate_crg",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_كسمل_بوكس": "jpylyzer.boxvalidator.BoxValidator.validate_xmlBox",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_كود": "jpylyzer.boxvalidator.BoxValidator.validate_cod",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_كوك": "jpylyzer.boxvalidator.BoxValidator.validate_coc",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_كولاور_سبيسيفيكاتيون_بوكس": "jpylyzer.boxvalidator.BoxValidator.validate_colourSpecificationBox",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_كوم": "jpylyzer.boxvalidator.BoxValidator.validate_com",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_كومبونينت_مابينج_بوكس": "jpylyzer.boxvalidator.BoxValidator.validate_componentMappingBox",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_كونتيجواوس_كوديستريم_بوكس": "jpylyzer.boxvalidator.BoxValidator.validate_contiguousCodestreamBox",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_ملف_نوع_بوكس": "jpylyzer.boxvalidator.BoxValidator.validate_fileTypeBox",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_ورل_بوكس": "jpylyzer.boxvalidator.BoxValidator.validate_urlBox",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_ونكنون_بوكس": "jpylyzer.boxvalidator.BoxValidator.validate_unknownBox",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_ويد_بوكس": "jpylyzer.boxvalidator.BoxValidator.validate_uuidBox",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_ويد_قائمة_بوكس": "jpylyzer.boxvalidator.BoxValidator.validate_uuidListBox",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_ويد_معلومات_بوكس": "jpylyzer.boxvalidator.BoxValidator.validate_uuidInfoBox",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_يك": "jpylyzer.boxvalidator.BoxValidator.validate_icc",
    "جبيليزير_بوكسفاليداتور_بوكس_فاليداتور_فاليدات_يماج_هيدير_بوكس": "jpylyzer.boxvalidator.BoxValidator.validate_imageHeaderBox",
    "جبيليزير_بيتيكونف_احذف_كونترول_تشاراكتيرس": "jpylyzer.byteconv.removeControlCharacters",
    "جبيليزير_بيتيكونف_احذف_نول_تيرميناتور": "jpylyzer.byteconv.removeNullTerminator",
    "جبيليزير_بيتيكونف_بايتات_إلى_U_شورت_صحيح": "jpylyzer.byteconv.bytesToUShortInt",
    "جبيليزير_بيتيكونف_بايتات_إلى_U_صحيح": "jpylyzer.byteconv.bytesToUInt",
    "جبيليزير_بيتيكونف_بايتات_إلى_U_لونج_لونج": "jpylyzer.byteconv.bytesToULongLong",
    "جبيليزير_بيتيكونف_بايتات_إلى_سيجنيد_حرف": "jpylyzer.byteconv.bytesToSignedChar",
    "جبيليزير_بيتيكونف_بايتات_إلى_نص": "jpylyzer.byteconv.bytesToText",
    "جبيليزير_بيتيكونف_بايتات_إلى_هيكس": "jpylyzer.byteconv.bytesToHex",
    "جبيليزير_بيتيكونف_بايتات_إلى_ونسيجنيد_حرف": "jpylyzer.byteconv.bytesToUnsignedChar",
    "جبيليزير_بيتيكونف_بايتات_إلى_ينتيجير": "jpylyzer.byteconv.bytesToInteger",
    "جبيليزير_بيتيكونف_يحتوي_كونترول_تشاراكتيرس": "jpylyzer.byteconv.containsControlCharacters",
    "جبيليزير_بيتيكونف_يسكترل": "jpylyzer.byteconv.isctrl",
    "جبيليزير_جبيليزير_اكتب_يليمينت": "jpylyzer.jpylyzer.writeElement",
    "جبيليزير_جبيليزير_بارس_كوماند_سطر": "jpylyzer.jpylyzer.parseCommandLine",
    "جبيليزير_جبيليزير_برينت_هيلب_اند_يكسيت": "jpylyzer.jpylyzer.printHelpAndExit",
    "جبيليزير_جبيليزير_تشيك_فيليس": "jpylyzer.jpylyzer.checkFiles",
    "جبيليزير_جبيليزير_تشيك_نو_ينبوت": "jpylyzer.jpylyzer.checkNoInput",
    "جبيليزير_جبيليزير_تشيك_نول_ارجس": "jpylyzer.jpylyzer.checkNullArgs",
    "جبيليزير_جبيليزير_تشيك_واحد_ملف": "jpylyzer.jpylyzer.checkOneFile",
    "جبيليزير_جبيليزير_جد_فيليس": "jpylyzer.jpylyzer.findFiles",
    "جبيليزير_جبيليزير_جلب_فيليس": "jpylyzer.jpylyzer.getFiles",
    "جبيليزير_جبيليزير_جلب_فيليس_فروم_تري": "jpylyzer.jpylyzer.getFilesFromTree",
    "جبيليزير_جبيليزير_جلب_فيليس_ويث_باتيرن_فروم_تري": "jpylyzer.jpylyzer.getFilesWithPatternFromTree",
    "جبيليزير_جبيليزير_جينيرات_بروبيرتيس_ريماب_تابل": "jpylyzer.jpylyzer.generatePropertiesRemapTable",
    "جبيليزير_جبيليزير_ستريب_سوروجات_أزواج": "jpylyzer.jpylyzer.stripSurrogatePairs",
    "جبيليزير_جبيليزير_ملف_إلى_بايتات": "jpylyzer.jpylyzer.fileToBytes",
    "جبيليزير_جبيليزير_ملف_إلى_ميموري_طبّق": "jpylyzer.jpylyzer.fileToMemoryMap",
    "جبيليزير_جبيليزير_مين": "jpylyzer.jpylyzer.main",
    "جبيليزير_شاريد_برينت_وارنينج": "jpylyzer.shared.printWarning",
    "جبيليزير_شاريد_خطأ_يكسيت": "jpylyzer.shared.errorExit",
    "جبيليزير_شاريد_قائمة_وكورينسيس_ار_كونتيجواوس": "jpylyzer.shared.listOccurrencesAreContiguous",
    "جبيليزير_شاريد_كونسيكوتيف": "jpylyzer.shared.consecutive",
    "جبيليزير_ميكس_ميكس": "jpylyzer.mix.Mix",
    "جبيليزير_ميكس_ميكس_أضف_يف_يكسيست": "jpylyzer.mix.Mix.addIfExist",
    "جبيليزير_ميكس_ميكس_جد_قيمة_ين_RDF": "jpylyzer.mix.Mix.findValueInRDF",
    "جبيليزير_ميكس_ميكس_جينيرات_ميكس": "jpylyzer.mix.Mix.generateMix",
    "جبيليزير_ميكس_ميكس_جينيرات_ميكس_باسيك_ديجيتال_وبجيكت_ينفورماتيون": "jpylyzer.mix.Mix.generateMixBasicDigitalObjectInformation",
    "جبيليزير_ميكس_ميكس_جينيرات_ميكس_باسيك_يماج_ينفورماتيون": "jpylyzer.mix.Mix.generateMixBasicImageInformation",
    "جبيليزير_ميكس_ميكس_جينيرات_ميكس_يماج_اسيسمينت_ميتاداتا": "jpylyzer.mix.Mix.generateMixImageAssessmentMetadata",
    "جبيليزير_ميكس_ميكس_جينيرات_ميكس_يماج_كابتور_ميتاداتا": "jpylyzer.mix.Mix.generateMixImageCaptureMetadata",
    "جبيليزير_يتباتش_توسترينج": "jpylyzer.etpatch.tostring",
    "جبيليزير_يتباتش_سوب_يليمينت": "jpylyzer.etpatch.SubElement",
    "جبيليزير_يتباتش_فرومسترينج": "jpylyzer.etpatch.fromstring",
    "جبيليزير_يتباتش_يليمينت": "jpylyzer.etpatch.Element",
    "جبيليزير_يتباتش_يليمينت_ألحق_تشيلد_تاج_ويث_نص": "jpylyzer.etpatch.Element.appendChildTagWithText",
    "جبيليزير_يتباتش_يليمينت_ألحق_يف_نوت_يمبتي": "jpylyzer.etpatch.Element.appendIfNotEmpty",
    "جبيليزير_يتباتش_يليمينت_توكسمل": "jpylyzer.etpatch.Element.toxml",
    "جبيليزير_يتباتش_يليمينت_جد_كل_نص": "jpylyzer.etpatch.Element.findAllText",
    "جبيليزير_يتباتش_يليمينت_جد_يليمينت_نص": "jpylyzer.etpatch.Element.findElementText",
    "جبيليزير_يتباتش_يليمينت_ماك_هومان_ريدابل": "jpylyzer.etpatch.Element.makeHumanReadable",
}

JPYLYZER_CONSTS = {
    "جبيليزير_إعداد_ERR_CODE_NO_يماجيس": "jpylyzer.config.ERR_CODE_NO_IMAGES",
    "جبيليزير_إعداد_INPUT_ريكورسيف_FLAG": "jpylyzer.config.INPUT_RECURSIVE_FLAG",
    "جبيليزير_إعداد_MIX_FLAG": "jpylyzer.config.MIX_FLAG",
    "جبيليزير_إعداد_NO_بريتي_XML_FLAG": "jpylyzer.config.NO_PRETTY_XML_FLAG",
    "جبيليزير_إعداد_UTF8_ينكودينج": "jpylyzer.config.UTF8_ENCODING",
    "جبيليزير_إعداد_اوتبوت_باكيت_ماركيرس_FLAG": "jpylyzer.config.OUTPUT_PACKET_MARKERS_FLAG",
    "جبيليزير_إعداد_اوتبوت_فيربوس_FLAG": "jpylyzer.config.OUTPUT_VERBOSE_FLAG",
    "جبيليزير_إعداد_بلاتفورم": "jpylyzer.config.PLATFORM",
    "جبيليزير_إعداد_بيثون_فيرسيون": "jpylyzer.config.PYTHON_VERSION",
    "جبيليزير_إعداد_فاليداتيون_فورمات": "jpylyzer.config.VALIDATION_FORMAT",
    "جبيليزير_إعداد_يكستراكت_NULL_تيرميناتيد_XML_FLAG": "jpylyzer.config.EXTRACT_NULL_TERMINATED_XML_FLAG",
    "جبيليزير_جبيليزير_LOC_ستشيما_نص_2": "jpylyzer.jpylyzer.LOC_SCHEMA_STRING_2",
    "جبيليزير_جبيليزير_NO_MMAP_LIB": "jpylyzer.jpylyzer.NO_MMAP_LIB",
    "جبيليزير_جبيليزير_NS_نص_2": "jpylyzer.jpylyzer.NS_STRING_2",
    "جبيليزير_جبيليزير_XSI_NS_نص": "jpylyzer.jpylyzer.XSI_NS_STRING",
    "جبيليزير_جبيليزير_سكريبت_NAME": "jpylyzer.jpylyzer.SCRIPT_NAME",
    "جبيليزير_جبيليزير_سكريبت_PATH": "jpylyzer.jpylyzer.SCRIPT_PATH",
}

IMPORT_MODULES = ['jpylyzer', 'jpylyzer.boxvalidator', 'jpylyzer.byteconv', 'jpylyzer.config', 'jpylyzer.etpatch', 'jpylyzer.jpylyzer', 'jpylyzer.mix', 'jpylyzer.shared']
IMPORT_CHECK = r"(?<![\w.])(?:jpylyzer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JPYLYZER_HELP = [
    "# jpylyzer - مكتبة jpylyzer للغة APL",
]

_JPYLYZER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jpylyzer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JPYLYZER_CONSTS:
        return JPYLYZER_CONSTS[word]
    if word in JPYLYZER_FUNCS:
        return JPYLYZER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JPYLYZER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JPYLYZER_TOKEN.sub(_jpylyzer_replace, text)
