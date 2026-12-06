"""مولّد تلقائياً — مكتبة diskcache_community لـ APL.

مكتبة diskcache_community للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية diskcache_community، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DISKCACHE_COMMUNITY_FUNCS = {
    "ديسكاتش_كومونيتي_اريس_بلين_مفتاح": "diskcache_community.arrays.plain_key",
    "ديسكاتش_كومونيتي_اريس_بوت_مفتاح": "diskcache_community.arrays.put_key",
    "ديسكاتش_كومونيتي_اريس_ستور": "diskcache_community.arrays.store",
    "ديسكاتش_كومونيتي_اريس_ونبيكلير": "diskcache_community.arrays.unpickler",
    "ديسكاتش_كومونيتي_بيرسيستينت_ديكوي": "diskcache_community.persistent.Deque",
    "ديسكاتش_كومونيتي_بيرسيستينت_ديكوي_ألحق": "diskcache_community.persistent.Deque.append",
    "ديسكاتش_كومونيتي_بيرسيستينت_ديكوي_ابيندليفت": "diskcache_community.persistent.Deque.appendleft",
    "ديسكاتش_كومونيتي_بيرسيستينت_ديكوي_احذف": "diskcache_community.persistent.Deque.remove",
    "ديسكاتش_كومونيتي_بيرسيستينت_ديكوي_اسحب": "diskcache_community.persistent.Deque.pop",
    "ديسكاتش_كومونيتي_بيرسيستينت_ديكوي_اطّلع": "diskcache_community.persistent.Deque.peek",
    "ديسكاتش_كومونيتي_بيرسيستينت_ديكوي_اعكس": "diskcache_community.persistent.Deque.reverse",
    "ديسكاتش_كومونيتي_بيرسيستينت_ديكوي_امسح": "diskcache_community.persistent.Deque.clear",
    "ديسكاتش_كومونيتي_بيرسيستينت_ديكوي_انسخ": "diskcache_community.persistent.Deque.copy",
    "ديسكاتش_كومونيتي_بيرسيستينت_ديكوي_بوبليفت": "diskcache_community.persistent.Deque.popleft",
    "ديسكاتش_كومونيتي_بيرسيستينت_ديكوي_بيكليفت": "diskcache_community.persistent.Deque.peekleft",
    "ديسكاتش_كومونيتي_بيرسيستينت_ديكوي_ترانساكت": "diskcache_community.persistent.Deque.transact",
    "ديسكاتش_كومونيتي_بيرسيستينت_ديكوي_دوّر": "diskcache_community.persistent.Deque.rotate",
    "ديسكاتش_كومونيتي_بيرسيستينت_ديكوي_عدد": "diskcache_community.persistent.Deque.count",
    "ديسكاتش_كومونيتي_بيرسيستينت_ديكوي_فرومكاتش": "diskcache_community.persistent.Deque.fromcache",
    "ديسكاتش_كومونيتي_بيرسيستينت_ديكوي_مدّد": "diskcache_community.persistent.Deque.extend",
    "ديسكاتش_كومونيتي_بيرسيستينت_ديكوي_يكستيندليفت": "diskcache_community.persistent.Deque.extendleft",
    "ديسكاتش_كومونيتي_بيرسيستينت_فهرس": "diskcache_community.persistent.Index",
    "ديسكاتش_كومونيتي_بيرسيستينت_فهرس_اسحب": "diskcache_community.persistent.Index.pop",
    "ديسكاتش_كومونيتي_بيرسيستينت_فهرس_اسحب_عنصراً": "diskcache_community.persistent.Index.popitem",
    "ديسكاتش_كومونيتي_بيرسيستينت_فهرس_امسح": "diskcache_community.persistent.Index.clear",
    "ديسكاتش_كومونيتي_بيرسيستينت_فهرس_بوش": "diskcache_community.persistent.Index.push",
    "ديسكاتش_كومونيتي_بيرسيستينت_فهرس_بول": "diskcache_community.persistent.Index.pull",
    "ديسكاتش_كومونيتي_بيرسيستينت_فهرس_بيكيتيم": "diskcache_community.persistent.Index.peekitem",
    "ديسكاتش_كومونيتي_بيرسيستينت_فهرس_ترانساكت": "diskcache_community.persistent.Index.transact",
    "ديسكاتش_كومونيتي_بيرسيستينت_فهرس_ضبط_افتراضي": "diskcache_community.persistent.Index.setdefault",
    "ديسكاتش_كومونيتي_بيرسيستينت_فهرس_عناصر": "diskcache_community.persistent.Index.items",
    "ديسكاتش_كومونيتي_بيرسيستينت_فهرس_فرومكاتش": "diskcache_community.persistent.Index.fromcache",
    "ديسكاتش_كومونيتي_بيرسيستينت_فهرس_قيم": "diskcache_community.persistent.Index.values",
    "ديسكاتش_كومونيتي_بيرسيستينت_فهرس_مفاتيح": "diskcache_community.persistent.Index.keys",
    "ديسكاتش_كومونيتي_بيرسيستينت_فهرس_ميمويز": "diskcache_community.persistent.Index.memoize",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة": "diskcache_community.djangocache.DjangoCache",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_أسقط_تاج_فهرس": "diskcache_community.djangocache.DjangoCache.drop_tag_index",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_أضف": "diskcache_community.djangocache.DjangoCache.add",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_أغلق": "diskcache_community.djangocache.DjangoCache.close",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_إحصاءات": "diskcache_community.djangocache.DjangoCache.stats",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_إنشاء_تاج_فهرس": "diskcache_community.djangocache.DjangoCache.create_tag_index",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_احذف": "diskcache_community.djangocache.DjangoCache.delete",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_اسحب": "diskcache_community.djangocache.DjangoCache.pop",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_اقرأ": "diskcache_community.djangocache.DjangoCache.read",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_امسح": "diskcache_community.djangocache.DjangoCache.clear",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_انتهاء": "diskcache_community.djangocache.DjangoCache.expire",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_تاوتش": "diskcache_community.djangocache.DjangoCache.touch",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_جلب": "diskcache_community.djangocache.DjangoCache.get",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_جلب_باكيند_مهلة": "diskcache_community.djangocache.DjangoCache.get_backend_timeout",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_ديكر": "diskcache_community.djangocache.DjangoCache.decr",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_ديكوي": "diskcache_community.djangocache.DjangoCache.deque",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_ذاكرة_مؤقتة": "diskcache_community.djangocache.DjangoCache.cache",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_ضبط": "diskcache_community.djangocache.DjangoCache.set",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_فهرس": "diskcache_community.djangocache.DjangoCache.index",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_كول": "diskcache_community.djangocache.DjangoCache.cull",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_ميمويز": "diskcache_community.djangocache.DjangoCache.memoize",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_يفيكت": "diskcache_community.djangocache.DjangoCache.evict",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_يملك_مفتاح": "diskcache_community.djangocache.DjangoCache.has_key",
    "ديسكاتش_كومونيتي_دجانجوكاتش_دجانجو_ذاكرة_مؤقتة_ينكر": "diskcache_community.djangocache.DjangoCache.incr",
    "ديسكاتش_كومونيتي_ريسيبيس_R_قفل": "diskcache_community.recipes.RLock",
    "ديسكاتش_كومونيتي_ريسيبيس_R_قفل_اكوير": "diskcache_community.recipes.RLock.acquire",
    "ديسكاتش_كومونيتي_ريسيبيس_R_قفل_ريليس": "diskcache_community.recipes.RLock.release",
    "ديسكاتش_كومونيتي_ريسيبيس_افيراجير": "diskcache_community.recipes.Averager",
    "ديسكاتش_كومونيتي_ريسيبيس_افيراجير_أضف": "diskcache_community.recipes.Averager.add",
    "ديسكاتش_كومونيتي_ريسيبيس_افيراجير_اسحب": "diskcache_community.recipes.Averager.pop",
    "ديسكاتش_كومونيتي_ريسيبيس_افيراجير_جلب": "diskcache_community.recipes.Averager.get",
    "ديسكاتش_كومونيتي_ريسيبيس_بارير": "diskcache_community.recipes.barrier",
    "ديسكاتش_كومونيتي_ريسيبيس_باونديد_سيمافور": "diskcache_community.recipes.BoundedSemaphore",
    "ديسكاتش_كومونيتي_ريسيبيس_باونديد_سيمافور_اكوير": "diskcache_community.recipes.BoundedSemaphore.acquire",
    "ديسكاتش_كومونيتي_ريسيبيس_باونديد_سيمافور_ريليس": "diskcache_community.recipes.BoundedSemaphore.release",
    "ديسكاتش_كومونيتي_ريسيبيس_ثروتل": "diskcache_community.recipes.throttle",
    "ديسكاتش_كومونيتي_ريسيبيس_قفل": "diskcache_community.recipes.Lock",
    "ديسكاتش_كومونيتي_ريسيبيس_قفل_اكوير": "diskcache_community.recipes.Lock.acquire",
    "ديسكاتش_كومونيتي_ريسيبيس_قفل_ريليس": "diskcache_community.recipes.Lock.release",
    "ديسكاتش_كومونيتي_ريسيبيس_قفل_لوكيد": "diskcache_community.recipes.Lock.locked",
    "ديسكاتش_كومونيتي_ريسيبيس_ميمويز_ستامبيد": "diskcache_community.recipes.memoize_stampede",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة": "diskcache_community.fanout.FanoutCache",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_أسقط_تاج_فهرس": "diskcache_community.fanout.FanoutCache.drop_tag_index",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_أضف": "diskcache_community.fanout.FanoutCache.add",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_أغلق": "diskcache_community.fanout.FanoutCache.close",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_إحصاءات": "diskcache_community.fanout.FanoutCache.stats",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_إنشاء_تاج_فهرس": "diskcache_community.fanout.FanoutCache.create_tag_index",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_احذف": "diskcache_community.fanout.FanoutCache.delete",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_اسحب": "diskcache_community.fanout.FanoutCache.pop",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_اقرأ": "diskcache_community.fanout.FanoutCache.read",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_امسح": "diskcache_community.fanout.FanoutCache.clear",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_انتهاء": "diskcache_community.fanout.FanoutCache.expire",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_تاوتش": "diskcache_community.fanout.FanoutCache.touch",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_ترانساكت": "diskcache_community.fanout.FanoutCache.transact",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_تشيك": "diskcache_community.fanout.FanoutCache.check",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_جلب": "diskcache_community.fanout.FanoutCache.get",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_ديكر": "diskcache_community.fanout.FanoutCache.decr",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_ديكوي": "diskcache_community.fanout.FanoutCache.deque",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة": "diskcache_community.fanout.FanoutCache.cache",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_ريسيت": "diskcache_community.fanout.FanoutCache.reset",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_ضبط": "diskcache_community.fanout.FanoutCache.set",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_فهرس": "diskcache_community.fanout.FanoutCache.index",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_فولوم": "diskcache_community.fanout.FanoutCache.volume",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_كول": "diskcache_community.fanout.FanoutCache.cull",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_ميمويز": "diskcache_community.fanout.FanoutCache.memoize",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_يفيكت": "diskcache_community.fanout.FanoutCache.evict",
    "ديسكاتش_كومونيتي_فاناوت_فاناوت_ذاكرة_مؤقتة_ينكر": "diskcache_community.fanout.FanoutCache.incr",
    "ديسكاتش_كومونيتي_كور_JSON_ديسك": "diskcache_community.core.JSONDisk",
    "ديسكاتش_كومونيتي_كور_JSON_ديسك_بوت": "diskcache_community.core.JSONDisk.put",
    "ديسكاتش_كومونيتي_كور_JSON_ديسك_جلب": "diskcache_community.core.JSONDisk.get",
    "ديسكاتش_كومونيتي_كور_JSON_ديسك_ستور": "diskcache_community.core.JSONDisk.store",
    "ديسكاتش_كومونيتي_كور_JSON_ديسك_فيتش": "diskcache_community.core.JSONDisk.fetch",
    "ديسكاتش_كومونيتي_كور_ارجس_إلى_مفتاح": "diskcache_community.core.args_to_key",
    "ديسكاتش_كومونيتي_كور_افتراضي_ديسك": "diskcache_community.core.default_disk",
    "ديسكاتش_كومونيتي_كور_اقرأ_فقط_خطأ": "diskcache_community.core.ReadOnlyError",
    "ديسكاتش_كومونيتي_كور_ديسك": "diskcache_community.core.Disk",
    "ديسكاتش_كومونيتي_كور_ديسك_احذف": "diskcache_community.core.Disk.remove",
    "ديسكاتش_كومونيتي_كور_ديسك_بوت": "diskcache_community.core.Disk.put",
    "ديسكاتش_كومونيتي_كور_ديسك_جلب": "diskcache_community.core.Disk.get",
    "ديسكاتش_كومونيتي_كور_ديسك_ستور": "diskcache_community.core.Disk.store",
    "ديسكاتش_كومونيتي_كور_ديسك_فيتش": "diskcache_community.core.Disk.fetch",
    "ديسكاتش_كومونيتي_كور_ديسك_فيلينام": "diskcache_community.core.Disk.filename",
    "ديسكاتش_كومونيتي_كور_ديسك_هاش": "diskcache_community.core.Disk.hash",
    "ديسكاتش_كومونيتي_كور_ديسك_ويث_خيارات": "diskcache_community.core.Disk.with_options",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة": "diskcache_community.core.Cache",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_أسقط_تاج_فهرس": "diskcache_community.core.Cache.drop_tag_index",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_أضف": "diskcache_community.core.Cache.add",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_أغلق": "diskcache_community.core.Cache.close",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_إحصاءات": "diskcache_community.core.Cache.stats",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_إنشاء_تاج_فهرس": "diskcache_community.core.Cache.create_tag_index",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_احذف": "diskcache_community.core.Cache.delete",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_اسحب": "diskcache_community.core.Cache.pop",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_اطّلع": "diskcache_community.core.Cache.peek",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_اقرأ": "diskcache_community.core.Cache.read",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_امسح": "diskcache_community.core.Cache.clear",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_انتهاء": "diskcache_community.core.Cache.expire",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_بوش": "diskcache_community.core.Cache.push",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_بول": "diskcache_community.core.Cache.pull",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_بيكيتيم": "diskcache_community.core.Cache.peekitem",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_تاوتش": "diskcache_community.core.Cache.touch",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_ترانساكت": "diskcache_community.core.Cache.transact",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_تشيك": "diskcache_community.core.Cache.check",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_جلب": "diskcache_community.core.Cache.get",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_ديكر": "diskcache_community.core.Cache.decr",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_ريسيت": "diskcache_community.core.Cache.reset",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_ضبط": "diskcache_community.core.Cache.set",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_فولوم": "diskcache_community.core.Cache.volume",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_كول": "diskcache_community.core.Cache.cull",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_ميمويز": "diskcache_community.core.Cache.memoize",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_يتيركيس": "diskcache_community.core.Cache.iterkeys",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_يفيكت": "diskcache_community.core.Cache.evict",
    "ديسكاتش_كومونيتي_كور_ذاكرة_مؤقتة_ينكر": "diskcache_community.core.Cache.incr",
    "ديسكاتش_كومونيتي_كور_ريسولف_يجنور": "diskcache_community.core.resolve_ignore",
    "ديسكاتش_كومونيتي_كور_ساف_JSON_ديسك": "diskcache_community.core.SafeJSONDisk",
    "ديسكاتش_كومونيتي_كور_ساف_JSON_ديسك_جلب": "diskcache_community.core.SafeJSONDisk.get",
    "ديسكاتش_كومونيتي_كور_ساف_JSON_ديسك_فيتش": "diskcache_community.core.SafeJSONDisk.fetch",
    "ديسكاتش_كومونيتي_كور_ساف_JSON_ديسك_ويث_نومبي": "diskcache_community.core.SafeJSONDisk.with_numpy",
    "ديسكاتش_كومونيتي_كور_ساف_ديسك": "diskcache_community.core.SafeDisk",
    "ديسكاتش_كومونيتي_كور_ساف_ديسك_احذف": "diskcache_community.core.SafeDisk.remove",
    "ديسكاتش_كومونيتي_كور_ساف_ديسك_بوت": "diskcache_community.core.SafeDisk.put",
    "ديسكاتش_كومونيتي_كور_ساف_ديسك_جلب": "diskcache_community.core.SafeDisk.get",
    "ديسكاتش_كومونيتي_كور_ساف_ديسك_ستور": "diskcache_community.core.SafeDisk.store",
    "ديسكاتش_كومونيتي_كور_ساف_ديسك_فيتش": "diskcache_community.core.SafeDisk.fetch",
    "ديسكاتش_كومونيتي_كور_ساف_ديسك_ويث_أنواع": "diskcache_community.core.SafeDisk.with_types",
    "ديسكاتش_كومونيتي_كور_ساف_ديسك_ويث_نومبي": "diskcache_community.core.SafeDisk.with_numpy",
    "ديسكاتش_كومونيتي_كور_ساف_ونبيكلير": "diskcache_community.core.SafeUnpickler",
    "ديسكاتش_كومونيتي_كور_ساف_ونبيكلير_جد_كلاس": "diskcache_community.core.SafeUnpickler.find_class",
    "ديسكاتش_كومونيتي_كور_فول_اسم": "diskcache_community.core.full_name",
    "ديسكاتش_كومونيتي_كور_كونستانت": "diskcache_community.core.Constant",
    "ديسكاتش_كومونيتي_كور_كونفيجور": "diskcache_community.core.configure",
    "ديسكاتش_كومونيتي_كور_مهلة": "diskcache_community.core.Timeout",
    "ديسكاتش_كومونيتي_كور_ناتيف_فيلينام": "diskcache_community.core.native_filename",
    "ديسكاتش_كومونيتي_كور_ونكنون_ملف_وارنينج": "diskcache_community.core.UnknownFileWarning",
    "ديسكاتش_كومونيتي_كور_يمبتي_دير_وارنينج": "diskcache_community.core.EmptyDirWarning",
}

DISKCACHE_COMMUNITY_CONSTS = {
    "ديسكاتش_كومونيتي_كور_ENV_DISK": "diskcache_community.core.ENV_DISK",
    "ديسكاتش_كومونيتي_كور_ENV_SAFE_TYPES": "diskcache_community.core.ENV_SAFE_TYPES",
    "ديسكاتش_كومونيتي_كور_ENV_SAFE_مودوليس": "diskcache_community.core.ENV_SAFE_MODULES",
    "ديسكاتش_كومونيتي_كور_MODE_NONE": "diskcache_community.core.MODE_NONE",
    "ديسكاتش_كومونيتي_كور_MODE_RAW": "diskcache_community.core.MODE_RAW",
    "ديسكاتش_كومونيتي_كور_MODE_TEXT": "diskcache_community.core.MODE_TEXT",
    "ديسكاتش_كومونيتي_كور_MODE_بيكل": "diskcache_community.core.MODE_PICKLE",
    "ديسكاتش_كومونيتي_كور_MODE_بيناري": "diskcache_community.core.MODE_BINARY",
    "ديسكاتش_كومونيتي_كور_دبنام": "diskcache_community.core.DBNAME",
}

IMPORT_MODULES = ['diskcache_community', 'diskcache_community.arrays', 'diskcache_community.core', 'diskcache_community.djangocache', 'diskcache_community.fanout', 'diskcache_community.persistent', 'diskcache_community.recipes']
IMPORT_CHECK = r"(?<![\w.])(?:diskcache_community)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DISKCACHE_COMMUNITY_HELP = [
    "# diskcache_community - مكتبة diskcache_community للغة APL",
]

_DISKCACHE_COMMUNITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _diskcache_community_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DISKCACHE_COMMUNITY_CONSTS:
        return DISKCACHE_COMMUNITY_CONSTS[word]
    if word in DISKCACHE_COMMUNITY_FUNCS:
        return DISKCACHE_COMMUNITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DISKCACHE_COMMUNITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DISKCACHE_COMMUNITY_TOKEN.sub(_diskcache_community_replace, text)
