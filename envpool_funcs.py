"""مولّد تلقائياً — مكتبة envpool لـ APL.

مكتبة envpool للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية envpool، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ENVPOOL_FUNCS = {
    "ينفبول_بيثون_ابي_بي_ينف": "envpool.python.api.py_env",
    "ينفبول_بيثون_بروتوكول_DM_ينف_بول": "envpool.python.protocol.DMEnvPool",
    "ينفبول_بيثون_بروتوكول_DM_ينف_بول_اكتيون_سبيك": "envpool.python.protocol.DMEnvPool.action_spec",
    "ينفبول_بيثون_بروتوكول_DM_ينف_بول_ريسيت": "envpool.python.protocol.DMEnvPool.reset",
    "ينفبول_بيثون_بروتوكول_DM_ينف_بول_ريكف": "envpool.python.protocol.DMEnvPool.recv",
    "ينفبول_بيثون_بروتوكول_DM_ينف_بول_ستيب": "envpool.python.protocol.DMEnvPool.step",
    "ينفبول_بيثون_بروتوكول_DM_ينف_بول_وبسيرفاتيون_سبيك": "envpool.python.protocol.DMEnvPool.observation_spec",
    "ينفبول_بيثون_بروتوكول_اري_سبيك": "envpool.python.protocol.ArraySpec",
    "ينفبول_بيثون_بروتوكول_جيمناسيوم_ينف_بول": "envpool.python.protocol.GymnasiumEnvPool",
    "ينفبول_بيثون_بروتوكول_جيمناسيوم_ينف_بول_ريسيت": "envpool.python.protocol.GymnasiumEnvPool.reset",
    "ينفبول_بيثون_بروتوكول_جيمناسيوم_ينف_بول_ريكف": "envpool.python.protocol.GymnasiumEnvPool.recv",
    "ينفبول_بيثون_بروتوكول_جيمناسيوم_ينف_بول_ستيب": "envpool.python.protocol.GymnasiumEnvPool.step",
    "ينفبول_بيثون_بروتوكول_ينف_بول": "envpool.python.protocol.EnvPool",
    "ينفبول_بيثون_بروتوكول_ينف_بول_أغلق": "envpool.python.protocol.EnvPool.close",
    "ينفبول_بيثون_بروتوكول_ينف_بول_اسينك_ريسيت": "envpool.python.protocol.EnvPool.async_reset",
    "ينفبول_بيثون_بروتوكول_ينف_بول_اكتيون_سبيك": "envpool.python.protocol.EnvPool.action_spec",
    "ينفبول_بيثون_بروتوكول_ينف_بول_ريسيت": "envpool.python.protocol.EnvPool.reset",
    "ينفبول_بيثون_بروتوكول_ينف_بول_ريكف": "envpool.python.protocol.EnvPool.recv",
    "ينفبول_بيثون_بروتوكول_ينف_بول_ريندير": "envpool.python.protocol.EnvPool.render",
    "ينفبول_بيثون_بروتوكول_ينف_بول_ستيب": "envpool.python.protocol.EnvPool.step",
    "ينفبول_بيثون_بروتوكول_ينف_بول_سيد": "envpool.python.protocol.EnvPool.seed",
    "ينفبول_بيثون_بروتوكول_ينف_بول_سيند": "envpool.python.protocol.EnvPool.send",
    "ينفبول_بيثون_بروتوكول_ينف_بول_كسلا": "envpool.python.protocol.EnvPool.xla",
    "ينفبول_بيثون_بروتوكول_ينف_بول_وبسيرفاتيون_سبيك": "envpool.python.protocol.EnvPool.observation_spec",
    "ينفبول_بيثون_بروتوكول_ينف_سبيك": "envpool.python.protocol.EnvSpec",
    "ينفبول_بيثون_بروتوكول_ينف_سبيك_اكتيون_سبيك": "envpool.python.protocol.EnvSpec.action_spec",
    "ينفبول_بيثون_بروتوكول_ينف_سبيك_وبسيرفاتيون_سبيك": "envpool.python.protocol.EnvSpec.observation_spec",
    "ينفبول_بيثون_بيانات_إلى_ناميدتوبل": "envpool.python.data.to_namedtuple",
    "ينفبول_بيثون_بيانات_إلى_نيستيد_قاموس": "envpool.python.data.to_nested_dict",
    "ينفبول_بيثون_بيانات_جيم_سبيك_ترانسفورم": "envpool.python.data.gym_spec_transform",
    "ينفبول_بيثون_بيانات_جيم_ستروكتور": "envpool.python.data.gym_structure",
    "ينفبول_بيثون_بيانات_جيمناسيوم_سبيك_ترانسفورم": "envpool.python.data.gymnasium_spec_transform",
    "ينفبول_بيثون_بيانات_دم_سبيك_ترانسفورم": "envpool.python.data.dm_spec_transform",
    "ينفبول_بيثون_بيانات_دم_ستروكتور": "envpool.python.data.dm_structure",
    "ينفبول_بيثون_جلفو_كونتيكست_بريلود_نوافذ_جل_دلس": "envpool.python.glfw_context.preload_windows_gl_dlls",
    "ينفبول_بيثون_جلفو_كونتيكست_تري_ينسور_موجوكو_جلفو_كونتيكست": "envpool.python.glfw_context.try_ensure_mujoco_glfw_context",
    "ينفبول_بيثون_جلفو_كونتيكست_ينسور_موجوكو_جلفو_كونتيكست": "envpool.python.glfw_context.ensure_mujoco_glfw_context",
    "ينفبول_بيثون_جيمناسيوم_ينفبول_جيمناسيوم_ينف_بول_ميتا": "envpool.python.gymnasium_envpool.GymnasiumEnvPoolMeta",
    "ينفبول_بيثون_جيمناسيوم_ينفبول_جيمناسيوم_ينف_بول_ميكسين": "envpool.python.gymnasium_envpool.GymnasiumEnvPoolMixin",
    "ينفبول_بيثون_جيمناسيوم_ينفبول_جيمناسيوم_ينف_بول_ميكسين_أغلق": "envpool.python.gymnasium_envpool.GymnasiumEnvPoolMixin.close",
    "ينفبول_بيثون_جيمناسيوم_ينفبول_جيمناسيوم_ينف_بول_ميكسين_ريسيت": "envpool.python.gymnasium_envpool.GymnasiumEnvPoolMixin.reset",
    "ينفبول_بيثون_دم_ينفبول_DM_ينف_بول_ميتا": "envpool.python.dm_envpool.DMEnvPoolMeta",
    "ينفبول_بيثون_دم_ينفبول_DM_ينف_بول_ميكسين": "envpool.python.dm_envpool.DMEnvPoolMixin",
    "ينفبول_بيثون_دم_ينفبول_DM_ينف_بول_ميكسين_اكتيون_سبيك": "envpool.python.dm_envpool.DMEnvPoolMixin.action_spec",
    "ينفبول_بيثون_دم_ينفبول_DM_ينف_بول_ميكسين_وبسيرفاتيون_سبيك": "envpool.python.dm_envpool.DMEnvPoolMixin.observation_spec",
    "ينفبول_بيثون_كسلا_تيمبلات_ماك_كسلا": "envpool.python.xla_template.make_xla",
    "ينفبول_بيثون_لاكس_كسلا_ميكسين": "envpool.python.lax.XlaMixin",
    "ينفبول_بيثون_لاكس_كسلا_ميكسين_كسلا": "envpool.python.lax.XlaMixin.xla",
    "ينفبول_بيثون_وتيلس_تشيك_مفتاح_دوبليكاتيون": "envpool.python.utils.check_key_duplication",
    "ينفبول_بيثون_ينف_سبيك_ينف_سبيك_ميتا": "envpool.python.env_spec.EnvSpecMeta",
    "ينفبول_بيثون_ينف_سبيك_ينف_سبيك_ميكسين": "envpool.python.env_spec.EnvSpecMixin",
    "ينفبول_بيثون_ينف_سبيك_ينف_سبيك_ميكسين_اكتيون_سبيك": "envpool.python.env_spec.EnvSpecMixin.action_spec",
    "ينفبول_بيثون_ينف_سبيك_ينف_سبيك_ميكسين_وبسيرفاتيون_سبيك": "envpool.python.env_spec.EnvSpecMixin.observation_spec",
    "ينفبول_بيثون_ينفبول_ينف_بول_ميكسين": "envpool.python.envpool.EnvPoolMixin",
    "ينفبول_بيثون_ينفبول_ينف_بول_ميكسين_أغلق": "envpool.python.envpool.EnvPoolMixin.close",
    "ينفبول_بيثون_ينفبول_ينف_بول_ميكسين_اسينك_ريسيت": "envpool.python.envpool.EnvPoolMixin.async_reset",
    "ينفبول_بيثون_ينفبول_ينف_بول_ميكسين_ريسيت": "envpool.python.envpool.EnvPoolMixin.reset",
    "ينفبول_بيثون_ينفبول_ينف_بول_ميكسين_ريكف": "envpool.python.envpool.EnvPoolMixin.recv",
    "ينفبول_بيثون_ينفبول_ينف_بول_ميكسين_ريندير": "envpool.python.envpool.EnvPoolMixin.render",
    "ينفبول_بيثون_ينفبول_ينف_بول_ميكسين_ستيب": "envpool.python.envpool.EnvPoolMixin.step",
    "ينفبول_بيثون_ينفبول_ينف_بول_ميكسين_سيد": "envpool.python.envpool.EnvPoolMixin.seed",
    "ينفبول_بيثون_ينفبول_ينف_بول_ميكسين_سيند": "envpool.python.envpool.EnvPoolMixin.send",
    "ينفبول_جومانجي_جومانجي_ريندير_ويث_جومانجي_بيثون_ريندير": "envpool.jumanji.jumanji_render.with_jumanji_python_render",
    "ينفبول_جومانجي_جومانجي_وفيسيال_ريندير_حدّث_ريندير_اوكس": "envpool.jumanji.jumanji_official_render.update_render_aux",
    "ينفبول_جومانجي_جومانجي_وفيسيال_ريندير_ريندير_وفيسيال_فرام": "envpool.jumanji.jumanji_official_render.render_official_frame",
    "ينفبول_جومانجي_جومانجي_وفيسيال_ريندير_كونفيجور_ماتبلوتليب": "envpool.jumanji.jumanji_official_render.configure_matplotlib",
    "ينفبول_ريجيستراتيون_اسيت_أساس_مسار": "envpool.registration.asset_base_path",
    "ينفبول_ريجيستراتيون_قائمة_كل_ينفس": "envpool.registration.list_all_envs",
    "ينفبول_ريجيستراتيون_ماك": "envpool.registration.make",
    "ينفبول_ريجيستراتيون_ماك_جيم": "envpool.registration.make_gym",
    "ينفبول_ريجيستراتيون_ماك_جيمناسيوم": "envpool.registration.make_gymnasium",
    "ينفبول_ريجيستراتيون_ماك_دم": "envpool.registration.make_dm",
    "ينفبول_ريجيستراتيون_ماك_سبيك": "envpool.registration.make_spec",
    "ينفبول_ريجيستراتيون_ينف_ريجيستري": "envpool.registration.EnvRegistry",
    "ينفبول_ريجيستراتيون_ينف_ريجيستري_ريجيستير": "envpool.registration.EnvRegistry.register",
    "ينفبول_ريجيستراتيون_ينف_ريجيستري_قائمة_كل_ينفس": "envpool.registration.EnvRegistry.list_all_envs",
    "ينفبول_ريجيستراتيون_ينف_ريجيستري_ماك": "envpool.registration.EnvRegistry.make",
    "ينفبول_ريجيستراتيون_ينف_ريجيستري_ماك_جيمناسيوم": "envpool.registration.EnvRegistry.make_gymnasium",
    "ينفبول_ريجيستراتيون_ينف_ريجيستري_ماك_دم": "envpool.registration.EnvRegistry.make_dm",
    "ينفبول_ريجيستراتيون_ينف_ريجيستري_ماك_سبيك": "envpool.registration.EnvRegistry.make_spec",
    "ينفبول_موجوكو_ميتاورلد_ريجيستراتيون_ميتاورلد_بوبليك_تاسك_اسم": "envpool.mujoco.metaworld.registration.metaworld_public_task_name",
    "ينفبول_موجوكو_ميتاورلد_ريجيستراتيون_ميتاورلد_تاسك_يد": "envpool.mujoco.metaworld.registration.metaworld_task_id",
    "ينفبول_موجوكو_ميوسويت_تاسكس_ميو_سويت_تاسك": "envpool.mujoco.myosuite.tasks.MyoSuiteTask",
    "ينفبول_مينيجريد_ديكود_ميسيون": "envpool.minigrid.decode_mission",
}

ENVPOOL_CONSTS = {
    "ينفبول_بيثون_بيانات_اكتيون_ثريشولد": "envpool.python.data.ACTION_THRESHOLD",
    "ينفبول_جومانجي_ريجيستراتيون_جومانجي_وراكل_فيرسيون": "envpool.jumanji.registration.JUMANJI_ORACLE_VERSION",
    "ينفبول_جومانجي_ريجيستراتيون_جومانجي_وراكل_كوميت": "envpool.jumanji.registration.JUMANJI_ORACLE_COMMIT",
    "ينفبول_موجوكو_ميوسويت_تاسكس_ميوسويت_وراكل_فيرسيون": "envpool.mujoco.myosuite.tasks.MYOSUITE_ORACLE_VERSION",
    "ينفبول_موجوكو_ميوسويت_تاسكس_ميوسويت_وراكل_كوميت": "envpool.mujoco.myosuite.tasks.MYOSUITE_ORACLE_COMMIT",
}

IMPORT_MODULES = ['envpool', 'envpool.jumanji.jumanji_official_render', 'envpool.jumanji.jumanji_render', 'envpool.jumanji.registration', 'envpool.minigrid', 'envpool.mujoco.metaworld.registration', 'envpool.mujoco.myosuite.tasks', 'envpool.python.api', 'envpool.python.data', 'envpool.python.dm_envpool', 'envpool.python.env_spec', 'envpool.python.envpool', 'envpool.python.glfw_context', 'envpool.python.gymnasium_envpool', 'envpool.python.lax', 'envpool.python.protocol', 'envpool.python.utils', 'envpool.python.xla_template', 'envpool.registration']
IMPORT_CHECK = r"(?<![\w.])(?:envpool)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ENVPOOL_HELP = [
    "# envpool - مكتبة envpool للغة APL",
]

_ENVPOOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _envpool_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ENVPOOL_CONSTS:
        return ENVPOOL_CONSTS[word]
    if word in ENVPOOL_FUNCS:
        return ENVPOOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ENVPOOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ENVPOOL_TOKEN.sub(_envpool_replace, text)
