"""مولّد تلقائياً — مكتبة pywebview لـ APL.

نوافذ ويب لسطح المكتب.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية webview، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYWEBVIEW_FUNCS = {
    "ويب_فيو_إنشاء_نافذة": "webview.create_window",
    "ويب_فيو_اكتيف_نافذة": "webview.active_window",
    "ويب_فيو_بدء": "webview.start",
    "ويب_فيو_حالة_حالة": "webview.state.State",
    "ويب_فيو_حالة_حالة_يفينت_نوع": "webview.state.StateEventType",
    "ويب_فيو_دوم_DOM_يفينت_هاندلير": "webview.dom.DOMEventHandler",
    "ويب_فيو_دوم_بروبسديكت_DOM_بروب_نوع": "webview.dom.propsdict.DOMPropType",
    "ويب_فيو_دوم_بروبسديكت_بروبس_قاموس": "webview.dom.propsdict.PropsDict",
    "ويب_فيو_دوم_بروبسديكت_بروبس_قاموس_اسحب": "webview.dom.propsdict.PropsDict.pop",
    "ويب_فيو_دوم_بروبسديكت_بروبس_قاموس_اسحب_عنصراً": "webview.dom.propsdict.PropsDict.popitem",
    "ويب_فيو_دوم_بروبسديكت_بروبس_قاموس_امسح": "webview.dom.propsdict.PropsDict.clear",
    "ويب_فيو_دوم_بروبسديكت_بروبس_قاموس_انسخ": "webview.dom.propsdict.PropsDict.copy",
    "ويب_فيو_دوم_بروبسديكت_بروبس_قاموس_جلب": "webview.dom.propsdict.PropsDict.get",
    "ويب_فيو_دوم_بروبسديكت_بروبس_قاموس_حدّث": "webview.dom.propsdict.PropsDict.update",
    "ويب_فيو_دوم_بروبسديكت_بروبس_قاموس_عناصر": "webview.dom.propsdict.PropsDict.items",
    "ويب_فيو_دوم_بروبسديكت_بروبس_قاموس_قيم": "webview.dom.propsdict.PropsDict.values",
    "ويب_فيو_دوم_بروبسديكت_بروبس_قاموس_مفاتيح": "webview.dom.propsdict.PropsDict.keys",
    "ويب_فيو_دوم_دوم_DOM": "webview.dom.dom.DOM",
    "ويب_فيو_دوم_دوم_DOM_إنشاء_يليمينت": "webview.dom.dom.DOM.create_element",
    "ويب_فيو_دوم_دوم_DOM_جلب_يليمينت": "webview.dom.dom.DOM.get_element",
    "ويب_فيو_دوم_دوم_DOM_جلب_يليمينتس": "webview.dom.dom.DOM.get_elements",
    "ويب_فيو_دوم_كلاسليست_كلاس_قائمة": "webview.dom.classlist.ClassList",
    "ويب_فيو_دوم_كلاسليست_كلاس_قائمة_ألحق": "webview.dom.classlist.ClassList.append",
    "ويب_فيو_دوم_كلاسليست_كلاس_قائمة_احذف": "webview.dom.classlist.ClassList.remove",
    "ويب_فيو_دوم_كلاسليست_كلاس_قائمة_امسح": "webview.dom.classlist.ClassList.clear",
    "ويب_فيو_دوم_كلاسليست_كلاس_قائمة_توجل": "webview.dom.classlist.ClassList.toggle",
    "ويب_فيو_دوم_مانيبولاتيون_نمط": "webview.dom.ManipulationMode",
    "ويب_فيو_دوم_يفينت_DOM_يفينت": "webview.dom.event.DOMEvent",
    "ويب_فيو_دوم_يليمينت_يليمينت": "webview.dom.element.Element",
    "ويب_فيو_دوم_يليمينت_يليمينت_ألحق": "webview.dom.element.Element.append",
    "ويب_فيو_دوم_يليمينت_يليمينت_احذف": "webview.dom.element.Element.remove",
    "ويب_فيو_دوم_يليمينت_يليمينت_انسخ": "webview.dom.element.Element.copy",
    "ويب_فيو_دوم_يليمينت_يليمينت_بلور": "webview.dom.element.Element.blur",
    "ويب_فيو_دوم_يليمينت_يليمينت_توجل": "webview.dom.element.Element.toggle",
    "ويب_فيو_دوم_يليمينت_يليمينت_شو": "webview.dom.element.Element.show",
    "ويب_فيو_دوم_يليمينت_يليمينت_عند": "webview.dom.element.Element.on",
    "ويب_فيو_دوم_يليمينت_يليمينت_فوكوس": "webview.dom.element.Element.focus",
    "ويب_فيو_دوم_يليمينت_يليمينت_موف": "webview.dom.element.Element.move",
    "ويب_فيو_دوم_يليمينت_يليمينت_هيد": "webview.dom.element.Element.hide",
    "ويب_فيو_دوم_يليمينت_يليمينت_وف": "webview.dom.element.Element.off",
    "ويب_فيو_دوم_يليمينت_يليمينت_يمبتي": "webview.dom.element.Element.empty",
    "ويب_فيو_سكرين_سكرين": "webview.screen.Screen",
    "ويب_فيو_ملف_ديالوج": "webview.FileDialog",
    "ويب_فيو_موديلس_ريسبونس": "webview.models.Response",
    "ويب_فيو_موديلس_ريكويست": "webview.models.Request",
    "ويب_فيو_مينو_مينو": "webview.menu.Menu",
    "ويب_فيو_مينو_مينو_اكتيون": "webview.menu.MenuAction",
    "ويب_فيو_مينو_مينو_سيباراتور": "webview.menu.MenuSeparator",
    "ويب_فيو_نافذة_فيكس_بوينت": "webview.window.FixPoint",
    "ويب_فيو_نافذة_نافذة": "webview.window.Window",
    "ويب_فيو_نافذة_نافذة_إنشاء_كونفيرماتيون_ديالوج": "webview.window.Window.create_confirmation_dialog",
    "ويب_فيو_نافذة_نافذة_إنشاء_ملف_ديالوج": "webview.window.Window.create_file_dialog",
    "ويب_فيو_نافذة_نافذة_امسح_كوكيس": "webview.window.Window.clear_cookies",
    "ويب_فيو_نافذة_نافذة_توجل_فولسكرين": "webview.window.Window.toggle_fullscreen",
    "ويب_فيو_نافذة_نافذة_جلب_كورينت_ورل": "webview.window.Window.get_current_url",
    "ويب_فيو_نافذة_نافذة_جلب_كوكيس": "webview.window.Window.get_cookies",
    "ويب_فيو_نافذة_نافذة_حمّل_كس": "webview.window.Window.load_css",
    "ويب_فيو_نافذة_نافذة_حمّل_هتمل": "webview.window.Window.load_html",
    "ويب_فيو_نافذة_نافذة_حمّل_ورل": "webview.window.Window.load_url",
    "ويب_فيو_نافذة_نافذة_ديستروي": "webview.window.Window.destroy",
    "ويب_فيو_نافذة_نافذة_ريستور": "webview.window.Window.restore",
    "ويب_فيو_نافذة_نافذة_ريسيز": "webview.window.Window.resize",
    "ويب_فيو_نافذة_نافذة_شغّل_جس": "webview.window.Window.run_js",
    "ويب_فيو_نافذة_نافذة_شو": "webview.window.Window.show",
    "ويب_فيو_نافذة_نافذة_ضبط_تيتل": "webview.window.Window.set_title",
    "ويب_فيو_نافذة_نافذة_ضبط_نافذة_حجم": "webview.window.Window.set_window_size",
    "ويب_فيو_نافذة_نافذة_ماكسيميز": "webview.window.Window.maximize",
    "ويب_فيو_نافذة_نافذة_موف": "webview.window.Window.move",
    "ويب_فيو_نافذة_نافذة_مينيميز": "webview.window.Window.minimize",
    "ويب_فيو_نافذة_نافذة_هيد": "webview.window.Window.hide",
    "ويب_فيو_نافذة_نافذة_يفالوات_جس": "webview.window.Window.evaluate_js",
    "ويب_فيو_نافذة_نافذة_يكسبوس": "webview.window.Window.expose",
    "ويب_فيو_هتب_بدء_جلوبال_سيرفير": "webview.http.start_global_server",
    "ويب_فيو_هتب_بدء_سيرفير": "webview.http.start_server",
    "ويب_فيو_هتب_بوتل_سيرفير": "webview.http.BottleServer",
    "ويب_فيو_هتب_بوتل_سيرفير_بدء_سيرفير": "webview.http.BottleServer.start_server",
    "ويب_فيو_هتب_ثريديد_ادابتير": "webview.http.ThreadedAdapter",
    "ويب_فيو_هتب_ثريديد_ادابتير_شغّل": "webview.http.ThreadedAdapter.run",
    "ويب_فيو_هتب_سلوسجي_ريف_سيرفير": "webview.http.SSLWSGIRefServer",
    "ويب_فيو_هتب_سلوسجي_ريف_سيرفير_شغّل": "webview.http.SSLWSGIRefServer.run",
    "ويب_فيو_هتب_سيرفير_ارجس": "webview.http.ServerArgs",
    "ويب_فيو_وتيل_أساس_وري": "webview.util.base_uri",
    "ويب_فيو_وتيل_إنشاء_كوكي": "webview.util.create_cookie",
    "ويب_فيو_وتيل_ابسباث": "webview.util.abspath",
    "ويب_فيو_وتيل_اندرويد_جار_مسار": "webview.util.android_jar_path",
    "ويب_فيو_وتيل_بارس_ملف_نوع": "webview.util.parse_file_type",
    "ويب_فيو_وتيل_جس_بريدج_استدعاء": "webview.util.js_bridge_call",
    "ويب_فيو_وتيل_جلب_اب_روت": "webview.util.get_app_root",
    "ويب_فيو_وتيل_جلب_جس_دير": "webview.util.get_js_dir",
    "ويب_فيو_وتيل_حمّل_جس_فيليس": "webview.util.load_js_files",
    "ويب_فيو_وتيل_رتّب_جس_فيليس": "webview.util.sort_js_files",
    "ويب_فيو_وتيل_سترينجيفي_هيديرس": "webview.util.stringify_headers",
    "ويب_فيو_وتيل_كس_إلى_كاميل": "webview.util.css_to_camel",
    "ويب_فيو_وتيل_نيدس_سيرفير": "webview.util.needs_server",
    "ويب_فيو_وتيل_يس_اب": "webview.util.is_app",
    "ويب_فيو_وتيل_يس_لوكال_ورل": "webview.util.is_local_url",
    "ويب_فيو_وتيل_يسكاب_نص": "webview.util.escape_string",
    "ويب_فيو_وتيل_يموتابل_قاموس": "webview.util.ImmutableDict",
    "ويب_فيو_وتيل_ينتيروب_دل_مسار": "webview.util.interop_dll_path",
    "ويب_فيو_وتيل_ينجيكت_أساس_وري": "webview.util.inject_base_uri",
    "ويب_فيو_وتيل_ينجيكت_بيويبفيو": "webview.util.inject_pywebview",
    "ويب_فيو_وتيل_ينفيرون_ألحق": "webview.util.environ_append",
    "ويب_فيو_يرورس_جافاسكريبت_استثناء": "webview.errors.JavascriptException",
    "ويب_فيو_يرورس_ويب_عرض_استثناء": "webview.errors.WebViewException",
    "ويب_فيو_يفينت_يفينت": "webview.event.Event",
    "ويب_فيو_يفينت_يفينت_امسح": "webview.event.Event.clear",
    "ويب_فيو_يفينت_يفينت_انتظار": "webview.event.Event.wait",
    "ويب_فيو_يفينت_يفينت_ضبط": "webview.event.Event.set",
    "ويب_فيو_يفينت_يفينت_كونتينير": "webview.event.EventContainer",
    "ويب_فيو_يفينت_يفينت_يس_ضبط": "webview.event.Event.is_set",
}

PYWEBVIEW_CONSTS = {
    "ويب_فيو_حالة_حالة_يفينت_نوع_احذف": "webview.state.StateEventType.DELETE",
    "ويب_فيو_حالة_حالة_يفينت_نوع_تشانج": "webview.state.StateEventType.CHANGE",
    "ويب_فيو_ملف_ديالوج_OPEN": "webview.FileDialog.OPEN",
    "ويب_فيو_ملف_ديالوج_SAVE": "webview.FileDialog.SAVE",
    "ويب_فيو_ملف_ديالوج_فولدير": "webview.FileDialog.FOLDER",
    "ويب_فيو_هتب_TYPE_تشيكينج": "webview.http.TYPE_CHECKING",
    "ويب_فيو_وتيل_TYPE_تشيكينج": "webview.util.TYPE_CHECKING",
    "ويب_فيو_وتيل_افتراضي_HTML": "webview.util.DEFAULT_HTML",
    "ويب_فيو_يفينت_TYPE_تشيكينج": "webview.event.TYPE_CHECKING",
}

IMPORT_MODULES = ['webview', 'webview.dom', 'webview.dom.classlist', 'webview.dom.dom', 'webview.dom.element', 'webview.dom.event', 'webview.dom.propsdict', 'webview.errors', 'webview.event', 'webview.guilib', 'webview.http', 'webview.menu', 'webview.models', 'webview.screen', 'webview.state', 'webview.util', 'webview.window']
IMPORT_CHECK = r"(?<![\w.])(?:webview)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYWEBVIEW_HELP = [
    "# pywebview - نوافذ ويب لسطح المكتب",
]

_PYWEBVIEW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pywebview_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYWEBVIEW_CONSTS:
        return PYWEBVIEW_CONSTS[word]
    if word in PYWEBVIEW_FUNCS:
        return PYWEBVIEW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYWEBVIEW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYWEBVIEW_TOKEN.sub(_pywebview_replace, text)
