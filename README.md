# مكتبة molotov للغة APL

مكتبة molotov للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `molotov`.

## التثبيت

```
عمار مكتبة تحميل molotov
```

أو من داخل مشروعك:

```apl
استورد molotov
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `molotov`، فلازم تكون متسطبة:

```
pip install molotov
```

## الكلمات اللي بتضيفها

**114 عنصراً عربياً** (الدوال: 112، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مولوتوف_إحصاءات_جلب_ستاتسد_كلينت` | `molotov.stats.get_statsd_client` | دالة |
| `مولوتوف_ابي_التالي_سيناريو` | `molotov.api.next_scenario` | دالة |
| `مولوتوف_ابي_بيك_سيناريو` | `molotov.api.pick_scenario` | دالة |
| `مولوتوف_ابي_تيردون` | `molotov.api.teardown` | دالة |
| `مولوتوف_ابي_تيردون_سيسيون` | `molotov.api.teardown_session` | دالة |
| `مولوتوف_ابي_جلب_سيناريو` | `molotov.api.get_scenario` | دالة |
| `مولوتوف_ابي_جلب_سيناريوس` | `molotov.api.get_scenarios` | دالة |
| `مولوتوف_ابي_جلب_فيكستور` | `molotov.api.get_fixture` | دالة |
| `مولوتوف_ابي_جلوبال_تيردون` | `molotov.api.global_teardown` | دالة |
| `مولوتوف_ابي_جلوبال_سيتوب` | `molotov.api.global_setup` | دالة |
| `مولوتوف_ابي_سيتوب` | `molotov.api.setup` | دالة |
| `مولوتوف_ابي_سيتوب_سيسيون` | `molotov.api.setup_session` | دالة |
| `مولوتوف_ابي_سيناريو` | `molotov.api.scenario` | دالة |
| `مولوتوف_ابي_سيناريو_بيكير` | `molotov.api.scenario_picker` | دالة |
| `مولوتوف_ابي_يفينتس` | `molotov.api.events` | دالة |
| `مولوتوف_دومي_ستارتينج` | `molotov.dummy.starting` | دالة |
| `مولوتوف_دومي_سيناريو_واحد` | `molotov.dummy.scenario_one` | دالة |
| `مولوتوف_رونير_رونير` | `molotov.runner.Runner` | دالة |
| `مولوتوف_رونير_رونير_إنشاء_وركيرس` | `molotov.runner.Runner.create_workers` | دالة |
| `مولوتوف_رونير_رونير_جاثير` | `molotov.runner.Runner.gather` | دالة |
| `مولوتوف_سيسيون_جلب_سيسيون` | `molotov.session.get_session` | دالة |
| `مولوتوف_سيسيون_جلب_كونتيكست` | `molotov.session.get_context` | دالة |
| `مولوتوف_سيسيون_جلب_يفينتير` | `molotov.session.get_eventer` | دالة |
| `مولوتوف_سيسيون_سيسيون_تراسير` | `molotov.session.SessionTracer` | دالة |
| `مولوتوف_سيسيون_سيسيون_تراسير_أضف_ليستينير` | `molotov.session.SessionTracer.add_listener` | دالة |
| `مولوتوف_سيسيون_سيسيون_تراسير_سيند_يفينت` | `molotov.session.SessionTracer.send_event` | دالة |
| `مولوتوف_سيسيون_لوجيد_كلينت_ريسبونس` | `molotov.session.LoggedClientResponse` | دالة |
| `مولوتوف_سيسيون_لوجيد_كلينت_ريكويست` | `molotov.session.LoggedClientRequest` | دالة |
| `مولوتوف_سيسيون_لوجيد_كلينت_ريكويست_سيند` | `molotov.session.LoggedClientRequest.send` | دالة |
| `مولوتوف_شاريد_تاسكس_تاسكس` | `molotov.shared.tasks.Tasks` | دالة |
| `مولوتوف_شاريد_تاسكس_تاسكس_أدرج` | `molotov.shared.tasks.Tasks.insert` | دالة |
| `مولوتوف_شاريد_تاسكس_تاسكس_جاثير` | `molotov.shared.tasks.Tasks.gather` | دالة |
| `مولوتوف_شاريد_تاسكس_تاسكس_ريسيت_تاسكس` | `molotov.shared.tasks.Tasks.reset_tasks` | دالة |
| `مولوتوف_شاريد_تاسكس_تاسكس_كانسيل_كل` | `molotov.shared.tasks.Tasks.cancel_all` | دالة |
| `مولوتوف_شاريد_تاسكس_تاسكس_ينسور_فوتور` | `molotov.shared.tasks.Tasks.ensure_future` | دالة |
| `مولوتوف_شاريد_كاونتير_كاونتير` | `molotov.shared.counter.Counter` | دالة |
| `مولوتوف_شاريد_كاونتير_كاونتيرس` | `molotov.shared.counter.Counters` | دالة |
| `مولوتوف_شاريد_كاونتير_كاونتيرس_إلى_قاموس` | `molotov.shared.counter.Counters.to_dict` | دالة |
| `مولوتوف_شاريد_كاونتير_كاونتيرس_عناصر` | `molotov.shared.counter.Counters.items` | دالة |
| `مولوتوف_شاريد_كاونتير_كاونتيرس_قيم` | `molotov.shared.counter.Counters.values` | دالة |
| `مولوتوف_شاريد_كاونتير_كاونتيرس_مفاتيح` | `molotov.shared.counter.Counters.keys` | دالة |
| `مولوتوف_شغّل_ديريكت_برينت` | `molotov.run.direct_print` | دالة |
| `مولوتوف_شغّل_شغّل` | `molotov.run.run` | دالة |
| `مولوتوف_شغّل_مين` | `molotov.run.main` | دالة |
| `مولوتوف_كويكستارت_فاليداتيون_خطأ` | `molotov.quickstart.ValidationError` | دالة |
| `مولوتوف_كويكستارت_مين` | `molotov.quickstart.main` | دالة |
| `مولوتوف_ليستينيرس_أساس_ليستينير` | `molotov.listeners.BaseListener` | دالة |
| `مولوتوف_ليستينيرس_ستداوت_ليستينير` | `molotov.listeners.StdoutListener` | دالة |
| `مولوتوف_ليستينيرس_ستداوت_ليستينير_عند_ريسبونس_ريسيفيد` | `molotov.listeners.StdoutListener.on_response_received` | دالة |
| `مولوتوف_ليستينيرس_ستداوت_ليستينير_عند_سيندينج_ريكويست` | `molotov.listeners.StdoutListener.on_sending_request` | دالة |
| `مولوتوف_ليستينيرس_كوستوم_ليستينير` | `molotov.listeners.CustomListener` | دالة |
| `مولوتوف_ليستينيرس_وريتير` | `molotov.listeners.Writer` | دالة |
| `مولوتوف_ليستينيرس_وريتير_اكتب` | `molotov.listeners.Writer.write` | دالة |
| `مولوتوف_ليستينيرس_يفينت_سيندير` | `molotov.listeners.EventSender` | دالة |
| `مولوتوف_ليستينيرس_يفينت_سيندير_أضف_ليستينير` | `molotov.listeners.EventSender.add_listener` | دالة |
| `مولوتوف_ليستينيرس_يفينت_سيندير_إيقاف` | `molotov.listeners.EventSender.stop` | دالة |
| `مولوتوف_ليستينيرس_يفينت_سيندير_ستوبيد` | `molotov.listeners.EventSender.stopped` | دالة |
| `مولوتوف_ليستينيرس_يفينت_سيندير_سيند_يفينت` | `molotov.listeners.EventSender.send_event` | دالة |
| `مولوتوف_وتيل_إيقاف` | `molotov.util.stop` | دالة |
| `مولوتوف_وتيل_إيقاف_ريسون` | `molotov.util.stop_reason` | دالة |
| `مولوتوف_وتيل_برينتابل_خطأ` | `molotov.util.printable_error` | دالة |
| `مولوتوف_وتيل_جسون_ريكويست` | `molotov.util.json_request` | دالة |
| `مولوتوف_وتيل_جلب_تيمير` | `molotov.util.get_timer` | دالة |
| `مولوتوف_وتيل_جلب_فار` | `molotov.util.get_var` | دالة |
| `مولوتوف_وتيل_خيار_خطأ` | `molotov.util.OptionError` | دالة |
| `مولوتوف_وتيل_ريكويست` | `molotov.util.request` | دالة |
| `مولوتوف_وتيل_ضبط_تيمير` | `molotov.util.set_timer` | دالة |
| `مولوتوف_وتيل_ضبط_فار` | `molotov.util.set_var` | دالة |
| `مولوتوف_وتيل_نو` | `molotov.util.now` | دالة |
| `مولوتوف_وتيل_هل_ستوبيد` | `molotov.util.is_stopped` | دالة |
| `مولوتوف_وتيل_يفينت_لوب` | `molotov.util.event_loop` | دالة |
| `مولوتوف_وتيل_يكسباند_خيارات` | `molotov.util.expand_options` | دالة |
| `مولوتوف_وركير_فيكستور_خطأ` | `molotov.worker.FixtureError` | دالة |
| `مولوتوف_وركير_وركير` | `molotov.worker.Worker` | دالة |
| `مولوتوف_وركير_وركير_برينت` | `molotov.worker.Worker.print` | دالة |
| `مولوتوف_وركير_وركير_تيردون` | `molotov.worker.Worker.teardown` | دالة |
| `مولوتوف_وركير_وركير_ستيب` | `molotov.worker.Worker.step` | دالة |
| `مولوتوف_وركير_وركير_سيتوب` | `molotov.worker.Worker.setup` | دالة |
| `مولوتوف_وركير_وركير_سيسيون_تيردون` | `molotov.worker.Worker.session_teardown` | دالة |
| `مولوتوف_وركير_وركير_سيسيون_سيتوب` | `molotov.worker.Worker.session_setup` | دالة |
| `مولوتوف_وركير_وركير_سيند_يفينت` | `molotov.worker.Worker.send_event` | دالة |
| `مولوتوف_وركير_وركير_شغّل` | `molotov.worker.Worker.run` | دالة |
| `مولوتوف_وي_اب_مولوتوف_اب` | `molotov.ui.app.MolotovApp` | دالة |
| `مولوتوف_وي_اب_مولوتوف_اب_إيقاف` | `molotov.ui.app.MolotovApp.stop` | دالة |
| `مولوتوف_وي_اب_مولوتوف_اب_بدء` | `molotov.ui.app.MolotovApp.start` | دالة |
| `مولوتوف_وي_اب_مولوتوف_اب_ريفريش_كونسول` | `molotov.ui.app.MolotovApp.refresh_console` | دالة |
| `مولوتوف_وي_كونتروليرس_أساس_كونترولير` | `molotov.ui.controllers.BaseController` | دالة |
| `مولوتوف_وي_كونتروليرس_أساس_كونترولير_إنشاء_كونتينت` | `molotov.ui.controllers.BaseController.create_content` | دالة |
| `مولوتوف_وي_كونتروليرس_أساس_كونترولير_اكتب` | `molotov.ui.controllers.BaseController.write` | دالة |
| `مولوتوف_وي_كونتروليرس_أساس_كونترولير_اكتب_سطر` | `molotov.ui.controllers.BaseController.write_line` | دالة |
| `مولوتوف_وي_كونتروليرس_أساس_كونترولير_جلب_مفتاح_بيندينجس` | `molotov.ui.controllers.BaseController.get_key_bindings` | دالة |
| `مولوتوف_وي_كونتروليرس_أساس_كونترولير_هل_فوكوسابل` | `molotov.ui.controllers.BaseController.is_focusable` | دالة |
| `مولوتوف_وي_كونتروليرس_إنشاء_مفتاح_بيندينجس` | `molotov.ui.controllers.create_key_bindings` | دالة |
| `مولوتوف_وي_كونتروليرس_تيرمينال_كونترولير` | `molotov.ui.controllers.TerminalController` | دالة |
| `مولوتوف_وي_كونتروليرس_تيرمينال_كونترولير_أغلق` | `molotov.ui.controllers.TerminalController.close` | دالة |
| `مولوتوف_وي_كونتروليرس_تيرمينال_كونترولير_إنشاء_كونتينت` | `molotov.ui.controllers.TerminalController.create_content` | دالة |
| `مولوتوف_وي_كونتروليرس_تيرمينال_كونترولير_اكتب` | `molotov.ui.controllers.TerminalController.write` | دالة |
| `مولوتوف_وي_كونتروليرس_سيمبل_كونترولير` | `molotov.ui.controllers.SimpleController` | دالة |
| `مولوتوف_وي_كونتروليرس_سيمبل_كونترولير_أغلق` | `molotov.ui.controllers.SimpleController.close` | دالة |
| `مولوتوف_وي_كونتروليرس_سيمبل_كونترولير_اكتب` | `molotov.ui.controllers.SimpleController.write` | دالة |
| `مولوتوف_وي_كونتروليرس_سيمبل_كونترولير_فرّغ` | `molotov.ui.controllers.SimpleController.dump` | دالة |
| `مولوتوف_وي_كونتروليرس_شغّل_ستاتوس` | `molotov.ui.controllers.RunStatus` | دالة |
| `مولوتوف_وي_كونتروليرس_شغّل_ستاتوس_إنشاء_كونتينت` | `molotov.ui.controllers.RunStatus.create_content` | دالة |
| `مولوتوف_وي_كونتروليرس_شغّل_ستاتوس_حدّث` | `molotov.ui.controllers.RunStatus.update` | دالة |
| `مولوتوف_وي_كونتروليرس_شغّل_ستاتوس_فورماتيد` | `molotov.ui.controllers.RunStatus.formatted` | دالة |
| `مولوتوف_وي_كونسول_شاريد_كونسول` | `molotov.ui.console.SharedConsole` | دالة |
| `مولوتوف_وي_كونسول_شاريد_كونسول_إيقاف` | `molotov.ui.console.SharedConsole.stop` | دالة |
| `مولوتوف_وي_كونسول_شاريد_كونسول_بدء` | `molotov.ui.console.SharedConsole.start` | دالة |
| `مولوتوف_وي_كونسول_شاريد_كونسول_برينت` | `molotov.ui.console.SharedConsole.print` | دالة |
| `مولوتوف_وي_كونسول_شاريد_كونسول_برينت_بلوك` | `molotov.ui.console.SharedConsole.print_block` | دالة |
| `مولوتوف_وي_كونسول_شاريد_كونسول_برينت_خطأ` | `molotov.ui.console.SharedConsole.print_error` | دالة |
| `مولوتوف_وي_كونسول_شاريد_كونسول_برينت_ريسولتس` | `molotov.ui.console.SharedConsole.print_results` | دالة |
| `مولوتوف_شغّل_HELLO` | `molotov.run.HELLO` | ثابت |
| `مولوتوف_شغّل_PYPY` | `molotov.run.PYPY` | ثابت |
