# مكتبة pywebview للغة APL

نوافذ ويب لسطح المكتب. كلمات عربية للغة APL تلف حزمة Python الحقيقية `webview`.

## التثبيت

```
عمار مكتبة تحميل pywebview
```

أو من داخل مشروعك:

```apl
استورد webview
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `webview`، فلازم تكون متسطبة:

```
pip install pywebview
```

## الكلمات اللي بتضيفها

**119 عنصراً عربياً** (الدوال: 110، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ويب_فيو_إنشاء_نافذة` | `webview.create_window` | دالة |
| `ويب_فيو_اكتيف_نافذة` | `webview.active_window` | دالة |
| `ويب_فيو_بدء` | `webview.start` | دالة |
| `ويب_فيو_حالة_حالة` | `webview.state.State` | دالة |
| `ويب_فيو_حالة_حالة_يفينت_نوع` | `webview.state.StateEventType` | دالة |
| `ويب_فيو_دوم_DOM_يفينت_هاندلير` | `webview.dom.DOMEventHandler` | دالة |
| `ويب_فيو_دوم_بروبسديكت_DOM_بروب_نوع` | `webview.dom.propsdict.DOMPropType` | دالة |
| `ويب_فيو_دوم_بروبسديكت_بروبس_قاموس` | `webview.dom.propsdict.PropsDict` | دالة |
| `ويب_فيو_دوم_بروبسديكت_بروبس_قاموس_اسحب` | `webview.dom.propsdict.PropsDict.pop` | دالة |
| `ويب_فيو_دوم_بروبسديكت_بروبس_قاموس_اسحب_عنصراً` | `webview.dom.propsdict.PropsDict.popitem` | دالة |
| `ويب_فيو_دوم_بروبسديكت_بروبس_قاموس_امسح` | `webview.dom.propsdict.PropsDict.clear` | دالة |
| `ويب_فيو_دوم_بروبسديكت_بروبس_قاموس_انسخ` | `webview.dom.propsdict.PropsDict.copy` | دالة |
| `ويب_فيو_دوم_بروبسديكت_بروبس_قاموس_جلب` | `webview.dom.propsdict.PropsDict.get` | دالة |
| `ويب_فيو_دوم_بروبسديكت_بروبس_قاموس_حدّث` | `webview.dom.propsdict.PropsDict.update` | دالة |
| `ويب_فيو_دوم_بروبسديكت_بروبس_قاموس_عناصر` | `webview.dom.propsdict.PropsDict.items` | دالة |
| `ويب_فيو_دوم_بروبسديكت_بروبس_قاموس_قيم` | `webview.dom.propsdict.PropsDict.values` | دالة |
| `ويب_فيو_دوم_بروبسديكت_بروبس_قاموس_مفاتيح` | `webview.dom.propsdict.PropsDict.keys` | دالة |
| `ويب_فيو_دوم_دوم_DOM` | `webview.dom.dom.DOM` | دالة |
| `ويب_فيو_دوم_دوم_DOM_إنشاء_يليمينت` | `webview.dom.dom.DOM.create_element` | دالة |
| `ويب_فيو_دوم_دوم_DOM_جلب_يليمينت` | `webview.dom.dom.DOM.get_element` | دالة |
| `ويب_فيو_دوم_دوم_DOM_جلب_يليمينتس` | `webview.dom.dom.DOM.get_elements` | دالة |
| `ويب_فيو_دوم_كلاسليست_كلاس_قائمة` | `webview.dom.classlist.ClassList` | دالة |
| `ويب_فيو_دوم_كلاسليست_كلاس_قائمة_ألحق` | `webview.dom.classlist.ClassList.append` | دالة |
| `ويب_فيو_دوم_كلاسليست_كلاس_قائمة_احذف` | `webview.dom.classlist.ClassList.remove` | دالة |
| `ويب_فيو_دوم_كلاسليست_كلاس_قائمة_امسح` | `webview.dom.classlist.ClassList.clear` | دالة |
| `ويب_فيو_دوم_كلاسليست_كلاس_قائمة_توجل` | `webview.dom.classlist.ClassList.toggle` | دالة |
| `ويب_فيو_دوم_مانيبولاتيون_نمط` | `webview.dom.ManipulationMode` | دالة |
| `ويب_فيو_دوم_يفينت_DOM_يفينت` | `webview.dom.event.DOMEvent` | دالة |
| `ويب_فيو_دوم_يليمينت_يليمينت` | `webview.dom.element.Element` | دالة |
| `ويب_فيو_دوم_يليمينت_يليمينت_ألحق` | `webview.dom.element.Element.append` | دالة |
| `ويب_فيو_دوم_يليمينت_يليمينت_احذف` | `webview.dom.element.Element.remove` | دالة |
| `ويب_فيو_دوم_يليمينت_يليمينت_انسخ` | `webview.dom.element.Element.copy` | دالة |
| `ويب_فيو_دوم_يليمينت_يليمينت_بلور` | `webview.dom.element.Element.blur` | دالة |
| `ويب_فيو_دوم_يليمينت_يليمينت_توجل` | `webview.dom.element.Element.toggle` | دالة |
| `ويب_فيو_دوم_يليمينت_يليمينت_شو` | `webview.dom.element.Element.show` | دالة |
| `ويب_فيو_دوم_يليمينت_يليمينت_عند` | `webview.dom.element.Element.on` | دالة |
| `ويب_فيو_دوم_يليمينت_يليمينت_فوكوس` | `webview.dom.element.Element.focus` | دالة |
| `ويب_فيو_دوم_يليمينت_يليمينت_موف` | `webview.dom.element.Element.move` | دالة |
| `ويب_فيو_دوم_يليمينت_يليمينت_هيد` | `webview.dom.element.Element.hide` | دالة |
| `ويب_فيو_دوم_يليمينت_يليمينت_وف` | `webview.dom.element.Element.off` | دالة |
| `ويب_فيو_دوم_يليمينت_يليمينت_يمبتي` | `webview.dom.element.Element.empty` | دالة |
| `ويب_فيو_سكرين_سكرين` | `webview.screen.Screen` | دالة |
| `ويب_فيو_ملف_ديالوج` | `webview.FileDialog` | دالة |
| `ويب_فيو_موديلس_ريسبونس` | `webview.models.Response` | دالة |
| `ويب_فيو_موديلس_ريكويست` | `webview.models.Request` | دالة |
| `ويب_فيو_مينو_مينو` | `webview.menu.Menu` | دالة |
| `ويب_فيو_مينو_مينو_اكتيون` | `webview.menu.MenuAction` | دالة |
| `ويب_فيو_مينو_مينو_سيباراتور` | `webview.menu.MenuSeparator` | دالة |
| `ويب_فيو_نافذة_فيكس_بوينت` | `webview.window.FixPoint` | دالة |
| `ويب_فيو_نافذة_نافذة` | `webview.window.Window` | دالة |
| `ويب_فيو_نافذة_نافذة_إنشاء_كونفيرماتيون_ديالوج` | `webview.window.Window.create_confirmation_dialog` | دالة |
| `ويب_فيو_نافذة_نافذة_إنشاء_ملف_ديالوج` | `webview.window.Window.create_file_dialog` | دالة |
| `ويب_فيو_نافذة_نافذة_امسح_كوكيس` | `webview.window.Window.clear_cookies` | دالة |
| `ويب_فيو_نافذة_نافذة_توجل_فولسكرين` | `webview.window.Window.toggle_fullscreen` | دالة |
| `ويب_فيو_نافذة_نافذة_جلب_كورينت_ورل` | `webview.window.Window.get_current_url` | دالة |
| `ويب_فيو_نافذة_نافذة_جلب_كوكيس` | `webview.window.Window.get_cookies` | دالة |
| `ويب_فيو_نافذة_نافذة_حمّل_كس` | `webview.window.Window.load_css` | دالة |
| `ويب_فيو_نافذة_نافذة_حمّل_هتمل` | `webview.window.Window.load_html` | دالة |
| `ويب_فيو_نافذة_نافذة_حمّل_ورل` | `webview.window.Window.load_url` | دالة |
| `ويب_فيو_نافذة_نافذة_ديستروي` | `webview.window.Window.destroy` | دالة |
| `ويب_فيو_نافذة_نافذة_ريستور` | `webview.window.Window.restore` | دالة |
| `ويب_فيو_نافذة_نافذة_ريسيز` | `webview.window.Window.resize` | دالة |
| `ويب_فيو_نافذة_نافذة_شغّل_جس` | `webview.window.Window.run_js` | دالة |
| `ويب_فيو_نافذة_نافذة_شو` | `webview.window.Window.show` | دالة |
| `ويب_فيو_نافذة_نافذة_ضبط_تيتل` | `webview.window.Window.set_title` | دالة |
| `ويب_فيو_نافذة_نافذة_ضبط_نافذة_حجم` | `webview.window.Window.set_window_size` | دالة |
| `ويب_فيو_نافذة_نافذة_ماكسيميز` | `webview.window.Window.maximize` | دالة |
| `ويب_فيو_نافذة_نافذة_موف` | `webview.window.Window.move` | دالة |
| `ويب_فيو_نافذة_نافذة_مينيميز` | `webview.window.Window.minimize` | دالة |
| `ويب_فيو_نافذة_نافذة_هيد` | `webview.window.Window.hide` | دالة |
| `ويب_فيو_نافذة_نافذة_يفالوات_جس` | `webview.window.Window.evaluate_js` | دالة |
| `ويب_فيو_نافذة_نافذة_يكسبوس` | `webview.window.Window.expose` | دالة |
| `ويب_فيو_هتب_بدء_جلوبال_سيرفير` | `webview.http.start_global_server` | دالة |
| `ويب_فيو_هتب_بدء_سيرفير` | `webview.http.start_server` | دالة |
| `ويب_فيو_هتب_بوتل_سيرفير` | `webview.http.BottleServer` | دالة |
| `ويب_فيو_هتب_بوتل_سيرفير_بدء_سيرفير` | `webview.http.BottleServer.start_server` | دالة |
| `ويب_فيو_هتب_ثريديد_ادابتير` | `webview.http.ThreadedAdapter` | دالة |
| `ويب_فيو_هتب_ثريديد_ادابتير_شغّل` | `webview.http.ThreadedAdapter.run` | دالة |
| `ويب_فيو_هتب_سلوسجي_ريف_سيرفير` | `webview.http.SSLWSGIRefServer` | دالة |
| `ويب_فيو_هتب_سلوسجي_ريف_سيرفير_شغّل` | `webview.http.SSLWSGIRefServer.run` | دالة |
| `ويب_فيو_هتب_سيرفير_ارجس` | `webview.http.ServerArgs` | دالة |
| `ويب_فيو_وتيل_أساس_وري` | `webview.util.base_uri` | دالة |
| `ويب_فيو_وتيل_إنشاء_كوكي` | `webview.util.create_cookie` | دالة |
| `ويب_فيو_وتيل_ابسباث` | `webview.util.abspath` | دالة |
| `ويب_فيو_وتيل_اندرويد_جار_مسار` | `webview.util.android_jar_path` | دالة |
| `ويب_فيو_وتيل_بارس_ملف_نوع` | `webview.util.parse_file_type` | دالة |
| `ويب_فيو_وتيل_جس_بريدج_استدعاء` | `webview.util.js_bridge_call` | دالة |
| `ويب_فيو_وتيل_جلب_اب_روت` | `webview.util.get_app_root` | دالة |
| `ويب_فيو_وتيل_جلب_جس_دير` | `webview.util.get_js_dir` | دالة |
| `ويب_فيو_وتيل_حمّل_جس_فيليس` | `webview.util.load_js_files` | دالة |
| `ويب_فيو_وتيل_رتّب_جس_فيليس` | `webview.util.sort_js_files` | دالة |
| `ويب_فيو_وتيل_سترينجيفي_هيديرس` | `webview.util.stringify_headers` | دالة |
| `ويب_فيو_وتيل_كس_إلى_كاميل` | `webview.util.css_to_camel` | دالة |
| `ويب_فيو_وتيل_نيدس_سيرفير` | `webview.util.needs_server` | دالة |
| `ويب_فيو_وتيل_يس_اب` | `webview.util.is_app` | دالة |
| `ويب_فيو_وتيل_يس_لوكال_ورل` | `webview.util.is_local_url` | دالة |
| `ويب_فيو_وتيل_يسكاب_نص` | `webview.util.escape_string` | دالة |
| `ويب_فيو_وتيل_يموتابل_قاموس` | `webview.util.ImmutableDict` | دالة |
| `ويب_فيو_وتيل_ينتيروب_دل_مسار` | `webview.util.interop_dll_path` | دالة |
| `ويب_فيو_وتيل_ينجيكت_أساس_وري` | `webview.util.inject_base_uri` | دالة |
| `ويب_فيو_وتيل_ينجيكت_بيويبفيو` | `webview.util.inject_pywebview` | دالة |
| `ويب_فيو_وتيل_ينفيرون_ألحق` | `webview.util.environ_append` | دالة |
| `ويب_فيو_يرورس_جافاسكريبت_استثناء` | `webview.errors.JavascriptException` | دالة |
| `ويب_فيو_يرورس_ويب_عرض_استثناء` | `webview.errors.WebViewException` | دالة |
| `ويب_فيو_يفينت_يفينت` | `webview.event.Event` | دالة |
| `ويب_فيو_يفينت_يفينت_امسح` | `webview.event.Event.clear` | دالة |
| `ويب_فيو_يفينت_يفينت_انتظار` | `webview.event.Event.wait` | دالة |
| `ويب_فيو_يفينت_يفينت_ضبط` | `webview.event.Event.set` | دالة |
| `ويب_فيو_يفينت_يفينت_كونتينير` | `webview.event.EventContainer` | دالة |
| `ويب_فيو_يفينت_يفينت_يس_ضبط` | `webview.event.Event.is_set` | دالة |
| `ويب_فيو_حالة_حالة_يفينت_نوع_احذف` | `webview.state.StateEventType.DELETE` | ثابت |
| `ويب_فيو_حالة_حالة_يفينت_نوع_تشانج` | `webview.state.StateEventType.CHANGE` | ثابت |
| `ويب_فيو_ملف_ديالوج_OPEN` | `webview.FileDialog.OPEN` | ثابت |
| `ويب_فيو_ملف_ديالوج_SAVE` | `webview.FileDialog.SAVE` | ثابت |
| `ويب_فيو_ملف_ديالوج_فولدير` | `webview.FileDialog.FOLDER` | ثابت |
| `ويب_فيو_هتب_TYPE_تشيكينج` | `webview.http.TYPE_CHECKING` | ثابت |
| `ويب_فيو_وتيل_TYPE_تشيكينج` | `webview.util.TYPE_CHECKING` | ثابت |
| `ويب_فيو_وتيل_افتراضي_HTML` | `webview.util.DEFAULT_HTML` | ثابت |
| `ويب_فيو_يفينت_TYPE_تشيكينج` | `webview.event.TYPE_CHECKING` | ثابت |
