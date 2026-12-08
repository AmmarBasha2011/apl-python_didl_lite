"""مولّد تلقائياً — مكتبة python_didl_lite لـ APL.

مكتبة didl_lite للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية didl_lite، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_DIDL_LITE_FUNCS = {
    "ديدل_ليت_ديدل_ليت_إلى_كسمل_نص": "didl_lite.didl_lite.to_xml_string",
    "ديدل_ليت_ديدل_ليت_البوم": "didl_lite.didl_lite.Album",
    "ديدل_ليت_ديدل_ليت_اوديو_بروجرام": "didl_lite.didl_lite.AudioProgram",
    "ديدل_ليت_ديدل_ليت_اوديو_برودكاست": "didl_lite.didl_lite.AudioBroadcast",
    "ديدل_ليت_ديدل_ليت_اوديو_بوك": "didl_lite.didl_lite.AudioBook",
    "ديدل_ليت_ديدل_ليت_اوديو_تشانيل_جمّع": "didl_lite.didl_lite.AudioChannelGroup",
    "ديدل_ليت_ديدل_ليت_اوديو_عنصر": "didl_lite.didl_lite.AudioItem",
    "ديدل_ليت_ديدل_ليت_بليليست_عنصر": "didl_lite.didl_lite.PlaylistItem",
    "ديدل_ليت_ديدل_ليت_بليليست_كونتينير": "didl_lite.didl_lite.PlaylistContainer",
    "ديدل_ليت_ديدل_ليت_بوكمارك_عنصر": "didl_lite.didl_lite.BookmarkItem",
    "ديدل_ليت_ديدل_ليت_بوكمارك_فولدير": "didl_lite.didl_lite.BookmarkFolder",
    "ديدل_ليت_ديدل_ليت_بيرسون": "didl_lite.didl_lite.Person",
    "ديدل_ليت_ديدل_ليت_تشانيل_جمّع": "didl_lite.didl_lite.ChannelGroup",
    "ديدل_ليت_ديدل_ليت_جينر": "didl_lite.didl_lite.Genre",
    "ديدل_ليت_ديدل_ليت_ديدل_ليت_استثناء": "didl_lite.didl_lite.DidlLiteException",
    "ديدل_ليت_ديدل_ليت_ديدل_وبجيكت": "didl_lite.didl_lite.DidlObject",
    "ديدل_ليت_ديدل_ليت_ديدل_وبجيكت_إلى_كسمل": "didl_lite.didl_lite.DidlObject.to_xml",
    "ديدل_ليت_ديدل_ليت_ديدل_وبجيكت_فروم_كسمل": "didl_lite.didl_lite.DidlObject.from_xml",
    "ديدل_ليت_ديدل_ليت_ديسكريبتور": "didl_lite.didl_lite.Descriptor",
    "ديدل_ليت_ديدل_ليت_ديسكريبتور_إلى_كسمل": "didl_lite.didl_lite.Descriptor.to_xml",
    "ديدل_ليت_ديدل_ليت_ديسكريبتور_فروم_كسمل": "didl_lite.didl_lite.Descriptor.from_xml",
    "ديدل_ليت_ديدل_ليت_ريساورك": "didl_lite.didl_lite.Resource",
    "ديدل_ليت_ديدل_ليت_ريساورك_إلى_كسمل": "didl_lite.didl_lite.Resource.to_xml",
    "ديدل_ليت_ديدل_ليت_ريساورك_فروم_كسمل": "didl_lite.didl_lite.Resource.from_xml",
    "ديدل_ليت_ديدل_ليت_ستوراج_سيستيم": "didl_lite.didl_lite.StorageSystem",
    "ديدل_ليت_ديدل_ليت_ستوراج_فولدير": "didl_lite.didl_lite.StorageFolder",
    "ديدل_ليت_ديدل_ليت_ستوراج_فولوم": "didl_lite.didl_lite.StorageVolume",
    "ديدل_ليت_ديدل_ليت_عنصر": "didl_lite.didl_lite.Item",
    "ديدل_ليت_ديدل_ليت_فروم_كسمل_نص": "didl_lite.didl_lite.from_xml_string",
    "ديدل_ليت_ديدل_ليت_فروم_كسمل_يل": "didl_lite.didl_lite.from_xml_el",
    "ديدل_ليت_ديدل_ليت_فوتو": "didl_lite.didl_lite.Photo",
    "ديدل_ليت_ديدل_ليت_فوتو_البوم": "didl_lite.didl_lite.PhotoAlbum",
    "ديدل_ليت_ديدل_ليت_فيديو_بروجرام": "didl_lite.didl_lite.VideoProgram",
    "ديدل_ليت_ديدل_ليت_فيديو_برودكاست": "didl_lite.didl_lite.VideoBroadcast",
    "ديدل_ليت_ديدل_ليت_فيديو_تشانيل_جمّع": "didl_lite.didl_lite.VideoChannelGroup",
    "ديدل_ليت_ديدل_ليت_فيديو_عنصر": "didl_lite.didl_lite.VideoItem",
    "ديدل_ليت_ديدل_ليت_كونتينير": "didl_lite.didl_lite.Container",
    "ديدل_ليت_ديدل_ليت_كونتينير_إلى_كسمل": "didl_lite.didl_lite.Container.to_xml",
    "ديدل_ليت_ديدل_ليت_كونتينير_فروم_كسمل": "didl_lite.didl_lite.Container.from_xml",
    "ديدل_ليت_ديدل_ليت_موسيك_ارتيست": "didl_lite.didl_lite.MusicArtist",
    "ديدل_ليت_ديدل_ليت_موسيك_البوم": "didl_lite.didl_lite.MusicAlbum",
    "ديدل_ليت_ديدل_ليت_موسيك_تراك": "didl_lite.didl_lite.MusicTrack",
    "ديدل_ليت_ديدل_ليت_موسيك_جينر": "didl_lite.didl_lite.MusicGenre",
    "ديدل_ليت_ديدل_ليت_موسيك_فيديو_كليب": "didl_lite.didl_lite.MusicVideoClip",
    "ديدل_ليت_ديدل_ليت_موفي": "didl_lite.didl_lite.Movie",
    "ديدل_ليت_ديدل_ليت_موفي_جينر": "didl_lite.didl_lite.MovieGenre",
    "ديدل_ليت_ديدل_ليت_نص_عنصر": "didl_lite.didl_lite.TextItem",
    "ديدل_ليت_ديدل_ليت_نوع_حسب_وبنب_كلاس": "didl_lite.didl_lite.type_by_upnp_class",
    "ديدل_ليت_ديدل_ليت_يبج_عنصر": "didl_lite.didl_lite.EpgItem",
    "ديدل_ليت_ديدل_ليت_يبج_كونتينير": "didl_lite.didl_lite.EpgContainer",
    "ديدل_ليت_ديدل_ليت_يماج_عنصر": "didl_lite.didl_lite.ImageItem",
    "ديدل_ليت_وتيلس_ديدل_بروبيرتي_ديف_مفتاح": "didl_lite.utils.didl_property_def_key",
    "ديدل_ليت_وتيلس_ديدل_بروبيرتي_مفتاح": "didl_lite.utils.didl_property_key",
    "ديدل_ليت_وتيلس_قسّم_ناميسباك_تاج": "didl_lite.utils.split_namespace_tag",
    "ديدل_ليت_وتيلس_يكسباند_ناميسباك_تاج": "didl_lite.utils.expand_namespace_tag",
}

PYTHON_DIDL_LITE_CONSTS = {
}

IMPORT_MODULES = ['didl_lite', 'didl_lite.didl_lite', 'didl_lite.utils']
IMPORT_CHECK = r"(?<![\w.])(?:didl_lite)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_DIDL_LITE_HELP = [
    "# python_didl_lite - مكتبة didl_lite للغة APL",
]

_PYTHON_DIDL_LITE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_didl_lite_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_DIDL_LITE_CONSTS:
        return PYTHON_DIDL_LITE_CONSTS[word]
    if word in PYTHON_DIDL_LITE_FUNCS:
        return PYTHON_DIDL_LITE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_DIDL_LITE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_DIDL_LITE_TOKEN.sub(_python_didl_lite_replace, text)
