"""مولّد تلقائياً — مكتبة aiohttp_asgi_connector لـ APL.

مكتبة aiohttp_asgi_connector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiohttp_asgi_connector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOHTTP_ASGI_CONNECTOR_FUNCS = {
    "يوهتب_اسجي_كونيكتور_ترانسبورت_ASGI_ترانسبورت": "aiohttp_asgi_connector.transport.ASGITransport",
    "يوهتب_اسجي_كونيكتور_ترانسبورت_ASGI_ترانسبورت_أغلق": "aiohttp_asgi_connector.transport.ASGITransport.close",
    "يوهتب_اسجي_كونيكتور_ترانسبورت_ASGI_ترانسبورت_اكتب": "aiohttp_asgi_connector.transport.ASGITransport.write",
    "يوهتب_اسجي_كونيكتور_ترانسبورت_ASGI_ترانسبورت_اكتب_مقطع": "aiohttp_asgi_connector.transport.ASGITransport.write_chunk",
    "يوهتب_اسجي_كونيكتور_ترانسبورت_ASGI_ترانسبورت_ستشيدول_هاندلير": "aiohttp_asgi_connector.transport.ASGITransport.schedule_handler",
    "يوهتب_اسجي_كونيكتور_ترانسبورت_ASGI_ترانسبورت_هل_كلوسينج": "aiohttp_asgi_connector.transport.ASGITransport.is_closing",
    "يوهتب_اسجي_كونيكتور_كونيكتور_ASGI_ابليكاتيون_كونيكتور": "aiohttp_asgi_connector.connector.ASGIApplicationConnector",
}

AIOHTTP_ASGI_CONNECTOR_CONSTS = {
    "يوهتب_اسجي_كونيكتور_ترانسبورت_TYPE_تشيكينج": "aiohttp_asgi_connector.transport.TYPE_CHECKING",
    "يوهتب_اسجي_كونيكتور_كونيكتور_TYPE_تشيكينج": "aiohttp_asgi_connector.connector.TYPE_CHECKING",
}

IMPORT_MODULES = ['aiohttp_asgi_connector', 'aiohttp_asgi_connector.connector', 'aiohttp_asgi_connector.transport']
IMPORT_CHECK = r"(?<![\w.])(?:aiohttp_asgi_connector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOHTTP_ASGI_CONNECTOR_HELP = [
    "# aiohttp_asgi_connector - مكتبة aiohttp_asgi_connector للغة APL",
]

_AIOHTTP_ASGI_CONNECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiohttp_asgi_connector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOHTTP_ASGI_CONNECTOR_CONSTS:
        return AIOHTTP_ASGI_CONNECTOR_CONSTS[word]
    if word in AIOHTTP_ASGI_CONNECTOR_FUNCS:
        return AIOHTTP_ASGI_CONNECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOHTTP_ASGI_CONNECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOHTTP_ASGI_CONNECTOR_TOKEN.sub(_aiohttp_asgi_connector_replace, text)
