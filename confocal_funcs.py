"""مولّد تلقائياً — مكتبة confocal لـ APL.

مكتبة confocal للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية confocal، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONFOCAL_FUNCS = {
    "كونفوكال_إعداد_أساس_إعداد": "confocal.config.BaseConfig",
    "كونفوكال_إعداد_أساس_إعداد_حمّل": "confocal.config.BaseConfig.load",
    "كونفوكال_إعداد_أساس_إعداد_سيتينجس_كوستوميس_ساورسيس": "confocal.config.BaseConfig.settings_customise_sources",
    "كونفوكال_إعداد_أساس_إعداد_موديل_بوست_ينيت": "confocal.config.BaseConfig.model_post_init",
    "كونفوكال_إعداد_أساس_إعداد_يكسبلين": "confocal.config.BaseConfig.explain",
    "كونفوكال_إعداد_بيفوت_إعداد_ساورسيس": "confocal.config.pivot_config_sources",
    "كونفوكال_إعداد_سطّح_قاموس": "confocal.config.flatten_dict",
    "كونفوكال_إعداد_شو_بروفينانك": "confocal.config.show_provenance",
    "كونفوكال_إعداد_شو_بروفينانك_نود": "confocal.config.show_provenance_node",
    "كونفوكال_إعداد_فيلد_ستيل": "confocal.config.FieldStyle",
    "كونفوكال_إعداد_كونفوكال_سيتينجس_إعداد_قاموس": "confocal.config.ConfocalSettingsConfigDict",
    "كونفوكال_إعداد_ينجيكت_بروفينانك": "confocal.config.inject_provenance",
    "كونفوكال_ساورسيس_انسيستور_إعداد_ميكسين": "confocal.sources.AncestorConfigMixin",
    "كونفوكال_ساورسيس_انسيستور_تومل_إعداد_سيتينجس_ساورك": "confocal.sources.AncestorTomlConfigSettingsSource",
    "كونفوكال_ساورسيس_انسيستور_يامل_إعداد_سيتينجس_ساورك": "confocal.sources.AncestorYamlConfigSettingsSource",
    "كونفوكال_ساورسيس_ينف_فار_تيمبلات_ميكسين": "confocal.sources.EnvVarTemplateMixin",
    "كونفوكال_وتيلس_بروفيل_كانديدات_مفاتيح": "confocal.utils.profile_candidate_keys",
    "كونفوكال_وتيلس_جد_كل_وبواردس": "confocal.utils.find_all_upwards",
    "كونفوكال_وتيلس_جد_وبواردس": "confocal.utils.find_upwards",
    "كونفوكال_وتيلس_جد_ين": "confocal.utils.find_in",
    "كونفوكال_وتيلس_ديب_ميرج": "confocal.utils.deep_merge",
    "كونفوكال_وتيلس_ريسولف_اكتيف_بروفيل_اسم": "confocal.utils.resolve_active_profile_name",
    "كونفوكال_وتيلس_وفيرلي_بروفيل": "confocal.utils.overlay_profile",
    "كونفوكال_وتيلس_وفيرلي_واحد": "confocal.utils.overlay_one",
}

CONFOCAL_CONSTS = {
}

IMPORT_MODULES = ['confocal', 'confocal.config', 'confocal.sources', 'confocal.utils']
IMPORT_CHECK = r"(?<![\w.])(?:confocal)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONFOCAL_HELP = [
    "# confocal - مكتبة confocal للغة APL",
]

_CONFOCAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _confocal_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONFOCAL_CONSTS:
        return CONFOCAL_CONSTS[word]
    if word in CONFOCAL_FUNCS:
        return CONFOCAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONFOCAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONFOCAL_TOKEN.sub(_confocal_replace, text)
