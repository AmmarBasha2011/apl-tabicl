"""مولّد تلقائياً — مكتبة tabicl لـ APL.

مكتبة tabicl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tabicl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TABICL_FUNCS = {
    "تابيكل_بريور_جراف_ليب_يفال_بلوت_سكالارس_بلوت_سكالارس": "tabicl.prior.graph_lib.eval.plot_scalars.plot_scalars",
    "تابيكل_بريور_جراف_ليب_يفال_بلوت_سكالارس_بلوت_هيستوجرامس": "tabicl.prior.graph_lib.eval.plot_scalars.plot_histograms",
    "تابيكل_بريور_جراف_ليب_يفال_بلوت_عشوائي_بوينتس_بلوت_عشوائي_بوينتس": "tabicl.prior.graph_lib.eval.plot_random_points.plot_random_points",
    "تابيكل_بريور_جراف_ليب_يفال_بلوت_عشوائي_بوينتس_بلوت_عشوائي_بوينتس_اكس": "tabicl.prior.graph_lib.eval.plot_random_points.plot_random_points_ax",
    "تابيكل_بريور_جراف_ليب_يفال_بلوت_عشوائي_داتاسيت_بلوت_عشوائي_داتاسيت": "tabicl.prior.graph_lib.eval.plot_random_dataset.plot_random_dataset",
    "تابيكل_بريور_جراف_ليب_يفال_بلوت_عشوائي_داتاسيت_بلوت_عشوائي_داتاسيت_اكس": "tabicl.prior.graph_lib.eval.plot_random_dataset.plot_random_dataset_ax",
    "تابيكل_بريور_جراف_ليب_يفال_بلوت_عشوائي_داج_بلوت_جراف_اكس": "tabicl.prior.graph_lib.eval.plot_random_dag.plot_graph_ax",
    "تابيكل_بريور_جراف_ليب_يفال_بلوت_عشوائي_داج_بلوت_عشوائي_جرافس": "tabicl.prior.graph_lib.eval.plot_random_dag.plot_random_graphs",
    "تابيكل_بريور_جراف_ليب_يفال_بلوت_عشوائي_ريج_1_د_داتاسيت_بلوت_عشوائي_داتاسيت": "tabicl.prior.graph_lib.eval.plot_random_reg_1d_dataset.plot_random_dataset",
    "تابيكل_بريور_جراف_ليب_يفال_بلوت_عشوائي_ريج_1_د_داتاسيت_بلوت_عشوائي_داتاسيت_اكس": "tabicl.prior.graph_lib.eval.plot_random_reg_1d_dataset.plot_random_dataset_ax",
    "تابيكل_بريور_جراف_ليب_يفال_بلوت_عشوائي_ريج_2_د_داتاسيت_بلوت_عشوائي_داتاسيت": "tabicl.prior.graph_lib.eval.plot_random_reg_2d_dataset.plot_random_dataset",
    "تابيكل_بريور_جراف_ليب_يفال_بلوت_عشوائي_ريج_2_د_داتاسيت_بلوت_عشوائي_داتاسيت_اكس": "tabicl.prior.graph_lib.eval.plot_random_reg_2d_dataset.plot_random_dataset_ax",
    "تابيكل_بريور_جراف_ليب_يفال_بلوت_عشوائي_فونكتيون_بلوت_عشوائي_فونكتيون_سورفاك": "tabicl.prior.graph_lib.eval.plot_random_function.plot_random_function_surface",
    "تابيكل_بريور_جراف_ليب_يفال_بلوت_عشوائي_فونكتيون_بلوت_فونكتيون_سورفاك_اكس": "tabicl.prior.graph_lib.eval.plot_random_function.plot_function_surface_ax",
    "تابيكل_بريور_جراف_ليب_يفال_بلوت_عشوائي_ماتريكس_بلوت_عشوائي_ماتريسيس": "tabicl.prior.graph_lib.eval.plot_random_matrix.plot_random_matrices",
    "تابيكل_بريور_جراف_ليب_يفال_بلوت_عشوائي_ماتريكس_بلوت_ماتريكس_اكس": "tabicl.prior.graph_lib.eval.plot_random_matrix.plot_matrix_ax",
    "تابيكل_بريور_جراف_ليب_يفال_بلوت_عشوائي_ويغتس_بلوت_عشوائي_ويغتس": "tabicl.prior.graph_lib.eval.plot_random_weights.plot_random_weights",
    "تابيكل_بريور_جراف_ليب_يفال_بلوت_عشوائي_ويغتس_بلوت_عشوائي_ويغتس_اكس": "tabicl.prior.graph_lib.eval.plot_random_weights.plot_random_weights_ax",
    "تابيكل_بريور_جراف_ليب_يفال_تشيك_رونتيم_ميسور_بريور_رونتيم": "tabicl.prior.graph_lib.eval.check_runtime.measure_prior_runtime",
    "تابيكل_بريور_جراف_ليب_يفال_تشيك_رونتيم_ميسور_فونكتيون_رونتيم": "tabicl.prior.graph_lib.eval.check_runtime.measure_function_runtime",
    "تابيكل_بريور_جراف_ليب_يفال_تشيك_رونتيم_ميسور_ماتريكس_رونتيم": "tabicl.prior.graph_lib.eval.check_runtime.measure_matrix_runtime",
    "تابيكل_بريور_جراف_ليب_يفال_تشيك_رونتيم_ميسور_ويغتس_رونتيم": "tabicl.prior.graph_lib.eval.check_runtime.measure_weights_runtime",
}

TABICL_CONSTS = {
}

IMPORT_MODULES = ['tabicl', 'tabicl.prior.graph_lib.eval.check_runtime', 'tabicl.prior.graph_lib.eval.plot_random_dag', 'tabicl.prior.graph_lib.eval.plot_random_dataset', 'tabicl.prior.graph_lib.eval.plot_random_function', 'tabicl.prior.graph_lib.eval.plot_random_matrix', 'tabicl.prior.graph_lib.eval.plot_random_points', 'tabicl.prior.graph_lib.eval.plot_random_reg_1d_dataset', 'tabicl.prior.graph_lib.eval.plot_random_reg_2d_dataset', 'tabicl.prior.graph_lib.eval.plot_random_weights', 'tabicl.prior.graph_lib.eval.plot_scalars']
IMPORT_CHECK = r"(?<![\w.])(?:tabicl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TABICL_HELP = [
    "# tabicl - مكتبة tabicl للغة APL",
]

_TABICL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tabicl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TABICL_CONSTS:
        return TABICL_CONSTS[word]
    if word in TABICL_FUNCS:
        return TABICL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TABICL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TABICL_TOKEN.sub(_tabicl_replace, text)
