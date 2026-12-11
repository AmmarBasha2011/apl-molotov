"""مولّد تلقائياً — مكتبة molotov لـ APL.

مكتبة molotov للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية molotov، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOLOTOV_FUNCS = {
    "مولوتوف_إحصاءات_جلب_ستاتسد_كلينت": "molotov.stats.get_statsd_client",
    "مولوتوف_ابي_التالي_سيناريو": "molotov.api.next_scenario",
    "مولوتوف_ابي_بيك_سيناريو": "molotov.api.pick_scenario",
    "مولوتوف_ابي_تيردون": "molotov.api.teardown",
    "مولوتوف_ابي_تيردون_سيسيون": "molotov.api.teardown_session",
    "مولوتوف_ابي_جلب_سيناريو": "molotov.api.get_scenario",
    "مولوتوف_ابي_جلب_سيناريوس": "molotov.api.get_scenarios",
    "مولوتوف_ابي_جلب_فيكستور": "molotov.api.get_fixture",
    "مولوتوف_ابي_جلوبال_تيردون": "molotov.api.global_teardown",
    "مولوتوف_ابي_جلوبال_سيتوب": "molotov.api.global_setup",
    "مولوتوف_ابي_سيتوب": "molotov.api.setup",
    "مولوتوف_ابي_سيتوب_سيسيون": "molotov.api.setup_session",
    "مولوتوف_ابي_سيناريو": "molotov.api.scenario",
    "مولوتوف_ابي_سيناريو_بيكير": "molotov.api.scenario_picker",
    "مولوتوف_ابي_يفينتس": "molotov.api.events",
    "مولوتوف_دومي_ستارتينج": "molotov.dummy.starting",
    "مولوتوف_دومي_سيناريو_واحد": "molotov.dummy.scenario_one",
    "مولوتوف_رونير_رونير": "molotov.runner.Runner",
    "مولوتوف_رونير_رونير_إنشاء_وركيرس": "molotov.runner.Runner.create_workers",
    "مولوتوف_رونير_رونير_جاثير": "molotov.runner.Runner.gather",
    "مولوتوف_سيسيون_جلب_سيسيون": "molotov.session.get_session",
    "مولوتوف_سيسيون_جلب_كونتيكست": "molotov.session.get_context",
    "مولوتوف_سيسيون_جلب_يفينتير": "molotov.session.get_eventer",
    "مولوتوف_سيسيون_سيسيون_تراسير": "molotov.session.SessionTracer",
    "مولوتوف_سيسيون_سيسيون_تراسير_أضف_ليستينير": "molotov.session.SessionTracer.add_listener",
    "مولوتوف_سيسيون_سيسيون_تراسير_سيند_يفينت": "molotov.session.SessionTracer.send_event",
    "مولوتوف_سيسيون_لوجيد_كلينت_ريسبونس": "molotov.session.LoggedClientResponse",
    "مولوتوف_سيسيون_لوجيد_كلينت_ريكويست": "molotov.session.LoggedClientRequest",
    "مولوتوف_سيسيون_لوجيد_كلينت_ريكويست_سيند": "molotov.session.LoggedClientRequest.send",
    "مولوتوف_شاريد_تاسكس_تاسكس": "molotov.shared.tasks.Tasks",
    "مولوتوف_شاريد_تاسكس_تاسكس_أدرج": "molotov.shared.tasks.Tasks.insert",
    "مولوتوف_شاريد_تاسكس_تاسكس_جاثير": "molotov.shared.tasks.Tasks.gather",
    "مولوتوف_شاريد_تاسكس_تاسكس_ريسيت_تاسكس": "molotov.shared.tasks.Tasks.reset_tasks",
    "مولوتوف_شاريد_تاسكس_تاسكس_كانسيل_كل": "molotov.shared.tasks.Tasks.cancel_all",
    "مولوتوف_شاريد_تاسكس_تاسكس_ينسور_فوتور": "molotov.shared.tasks.Tasks.ensure_future",
    "مولوتوف_شاريد_كاونتير_كاونتير": "molotov.shared.counter.Counter",
    "مولوتوف_شاريد_كاونتير_كاونتيرس": "molotov.shared.counter.Counters",
    "مولوتوف_شاريد_كاونتير_كاونتيرس_إلى_قاموس": "molotov.shared.counter.Counters.to_dict",
    "مولوتوف_شاريد_كاونتير_كاونتيرس_عناصر": "molotov.shared.counter.Counters.items",
    "مولوتوف_شاريد_كاونتير_كاونتيرس_قيم": "molotov.shared.counter.Counters.values",
    "مولوتوف_شاريد_كاونتير_كاونتيرس_مفاتيح": "molotov.shared.counter.Counters.keys",
    "مولوتوف_شغّل_ديريكت_برينت": "molotov.run.direct_print",
    "مولوتوف_شغّل_شغّل": "molotov.run.run",
    "مولوتوف_شغّل_مين": "molotov.run.main",
    "مولوتوف_كويكستارت_فاليداتيون_خطأ": "molotov.quickstart.ValidationError",
    "مولوتوف_كويكستارت_مين": "molotov.quickstart.main",
    "مولوتوف_ليستينيرس_أساس_ليستينير": "molotov.listeners.BaseListener",
    "مولوتوف_ليستينيرس_ستداوت_ليستينير": "molotov.listeners.StdoutListener",
    "مولوتوف_ليستينيرس_ستداوت_ليستينير_عند_ريسبونس_ريسيفيد": "molotov.listeners.StdoutListener.on_response_received",
    "مولوتوف_ليستينيرس_ستداوت_ليستينير_عند_سيندينج_ريكويست": "molotov.listeners.StdoutListener.on_sending_request",
    "مولوتوف_ليستينيرس_كوستوم_ليستينير": "molotov.listeners.CustomListener",
    "مولوتوف_ليستينيرس_وريتير": "molotov.listeners.Writer",
    "مولوتوف_ليستينيرس_وريتير_اكتب": "molotov.listeners.Writer.write",
    "مولوتوف_ليستينيرس_يفينت_سيندير": "molotov.listeners.EventSender",
    "مولوتوف_ليستينيرس_يفينت_سيندير_أضف_ليستينير": "molotov.listeners.EventSender.add_listener",
    "مولوتوف_ليستينيرس_يفينت_سيندير_إيقاف": "molotov.listeners.EventSender.stop",
    "مولوتوف_ليستينيرس_يفينت_سيندير_ستوبيد": "molotov.listeners.EventSender.stopped",
    "مولوتوف_ليستينيرس_يفينت_سيندير_سيند_يفينت": "molotov.listeners.EventSender.send_event",
    "مولوتوف_وتيل_إيقاف": "molotov.util.stop",
    "مولوتوف_وتيل_إيقاف_ريسون": "molotov.util.stop_reason",
    "مولوتوف_وتيل_برينتابل_خطأ": "molotov.util.printable_error",
    "مولوتوف_وتيل_جسون_ريكويست": "molotov.util.json_request",
    "مولوتوف_وتيل_جلب_تيمير": "molotov.util.get_timer",
    "مولوتوف_وتيل_جلب_فار": "molotov.util.get_var",
    "مولوتوف_وتيل_خيار_خطأ": "molotov.util.OptionError",
    "مولوتوف_وتيل_ريكويست": "molotov.util.request",
    "مولوتوف_وتيل_ضبط_تيمير": "molotov.util.set_timer",
    "مولوتوف_وتيل_ضبط_فار": "molotov.util.set_var",
    "مولوتوف_وتيل_نو": "molotov.util.now",
    "مولوتوف_وتيل_هل_ستوبيد": "molotov.util.is_stopped",
    "مولوتوف_وتيل_يفينت_لوب": "molotov.util.event_loop",
    "مولوتوف_وتيل_يكسباند_خيارات": "molotov.util.expand_options",
    "مولوتوف_وركير_فيكستور_خطأ": "molotov.worker.FixtureError",
    "مولوتوف_وركير_وركير": "molotov.worker.Worker",
    "مولوتوف_وركير_وركير_برينت": "molotov.worker.Worker.print",
    "مولوتوف_وركير_وركير_تيردون": "molotov.worker.Worker.teardown",
    "مولوتوف_وركير_وركير_ستيب": "molotov.worker.Worker.step",
    "مولوتوف_وركير_وركير_سيتوب": "molotov.worker.Worker.setup",
    "مولوتوف_وركير_وركير_سيسيون_تيردون": "molotov.worker.Worker.session_teardown",
    "مولوتوف_وركير_وركير_سيسيون_سيتوب": "molotov.worker.Worker.session_setup",
    "مولوتوف_وركير_وركير_سيند_يفينت": "molotov.worker.Worker.send_event",
    "مولوتوف_وركير_وركير_شغّل": "molotov.worker.Worker.run",
    "مولوتوف_وي_اب_مولوتوف_اب": "molotov.ui.app.MolotovApp",
    "مولوتوف_وي_اب_مولوتوف_اب_إيقاف": "molotov.ui.app.MolotovApp.stop",
    "مولوتوف_وي_اب_مولوتوف_اب_بدء": "molotov.ui.app.MolotovApp.start",
    "مولوتوف_وي_اب_مولوتوف_اب_ريفريش_كونسول": "molotov.ui.app.MolotovApp.refresh_console",
    "مولوتوف_وي_كونتروليرس_أساس_كونترولير": "molotov.ui.controllers.BaseController",
    "مولوتوف_وي_كونتروليرس_أساس_كونترولير_إنشاء_كونتينت": "molotov.ui.controllers.BaseController.create_content",
    "مولوتوف_وي_كونتروليرس_أساس_كونترولير_اكتب": "molotov.ui.controllers.BaseController.write",
    "مولوتوف_وي_كونتروليرس_أساس_كونترولير_اكتب_سطر": "molotov.ui.controllers.BaseController.write_line",
    "مولوتوف_وي_كونتروليرس_أساس_كونترولير_جلب_مفتاح_بيندينجس": "molotov.ui.controllers.BaseController.get_key_bindings",
    "مولوتوف_وي_كونتروليرس_أساس_كونترولير_هل_فوكوسابل": "molotov.ui.controllers.BaseController.is_focusable",
    "مولوتوف_وي_كونتروليرس_إنشاء_مفتاح_بيندينجس": "molotov.ui.controllers.create_key_bindings",
    "مولوتوف_وي_كونتروليرس_تيرمينال_كونترولير": "molotov.ui.controllers.TerminalController",
    "مولوتوف_وي_كونتروليرس_تيرمينال_كونترولير_أغلق": "molotov.ui.controllers.TerminalController.close",
    "مولوتوف_وي_كونتروليرس_تيرمينال_كونترولير_إنشاء_كونتينت": "molotov.ui.controllers.TerminalController.create_content",
    "مولوتوف_وي_كونتروليرس_تيرمينال_كونترولير_اكتب": "molotov.ui.controllers.TerminalController.write",
    "مولوتوف_وي_كونتروليرس_سيمبل_كونترولير": "molotov.ui.controllers.SimpleController",
    "مولوتوف_وي_كونتروليرس_سيمبل_كونترولير_أغلق": "molotov.ui.controllers.SimpleController.close",
    "مولوتوف_وي_كونتروليرس_سيمبل_كونترولير_اكتب": "molotov.ui.controllers.SimpleController.write",
    "مولوتوف_وي_كونتروليرس_سيمبل_كونترولير_فرّغ": "molotov.ui.controllers.SimpleController.dump",
    "مولوتوف_وي_كونتروليرس_شغّل_ستاتوس": "molotov.ui.controllers.RunStatus",
    "مولوتوف_وي_كونتروليرس_شغّل_ستاتوس_إنشاء_كونتينت": "molotov.ui.controllers.RunStatus.create_content",
    "مولوتوف_وي_كونتروليرس_شغّل_ستاتوس_حدّث": "molotov.ui.controllers.RunStatus.update",
    "مولوتوف_وي_كونتروليرس_شغّل_ستاتوس_فورماتيد": "molotov.ui.controllers.RunStatus.formatted",
    "مولوتوف_وي_كونسول_شاريد_كونسول": "molotov.ui.console.SharedConsole",
    "مولوتوف_وي_كونسول_شاريد_كونسول_إيقاف": "molotov.ui.console.SharedConsole.stop",
    "مولوتوف_وي_كونسول_شاريد_كونسول_بدء": "molotov.ui.console.SharedConsole.start",
    "مولوتوف_وي_كونسول_شاريد_كونسول_برينت": "molotov.ui.console.SharedConsole.print",
    "مولوتوف_وي_كونسول_شاريد_كونسول_برينت_بلوك": "molotov.ui.console.SharedConsole.print_block",
    "مولوتوف_وي_كونسول_شاريد_كونسول_برينت_خطأ": "molotov.ui.console.SharedConsole.print_error",
    "مولوتوف_وي_كونسول_شاريد_كونسول_برينت_ريسولتس": "molotov.ui.console.SharedConsole.print_results",
}

MOLOTOV_CONSTS = {
    "مولوتوف_شغّل_HELLO": "molotov.run.HELLO",
    "مولوتوف_شغّل_PYPY": "molotov.run.PYPY",
}

IMPORT_MODULES = ['molotov', 'molotov.api', 'molotov.dummy', 'molotov.listeners', 'molotov.quickstart', 'molotov.run', 'molotov.runner', 'molotov.session', 'molotov.shared.counter', 'molotov.shared.tasks', 'molotov.stats', 'molotov.ui.app', 'molotov.ui.console', 'molotov.ui.controllers', 'molotov.util', 'molotov.worker']
IMPORT_CHECK = r"(?<![\w.])(?:molotov)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOLOTOV_HELP = [
    "# molotov - مكتبة molotov للغة APL",
]

_MOLOTOV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _molotov_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOLOTOV_CONSTS:
        return MOLOTOV_CONSTS[word]
    if word in MOLOTOV_FUNCS:
        return MOLOTOV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOLOTOV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOLOTOV_TOKEN.sub(_molotov_replace, text)
