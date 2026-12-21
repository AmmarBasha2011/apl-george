"""مولّد تلقائياً — مكتبة george لـ APL.

مكتبة george للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية george، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GEORGE_FUNCS = {
    "جورج_جب_GP": "george.gp.GP",
    "جورج_جب_GP_ابلي_ينفيرس": "george.gp.GP.apply_inverse",
    "جورج_جب_GP_بارس_سامبليس": "george.gp.GP.parse_samples",
    "جورج_جب_GP_بريديكت": "george.gp.GP.predict",
    "جورج_جب_GP_جراد_سجل_ليكيليهود": "george.gp.GP.grad_log_likelihood",
    "جورج_جب_GP_جراد_لنليكيليهود": "george.gp.GP.grad_lnlikelihood",
    "جورج_جب_GP_جراد_نل": "george.gp.GP.grad_nll",
    "جورج_جب_GP_جلب_جرادينت": "george.gp.GP.get_gradient",
    "جورج_جب_GP_جلب_قيمة": "george.gp.GP.get_value",
    "جورج_جب_GP_جلب_ماتريكس": "george.gp.GP.get_matrix",
    "جورج_جب_GP_ريكومبوت": "george.gp.GP.recompute",
    "جورج_جب_GP_سجل_ليكيليهود": "george.gp.GP.log_likelihood",
    "جورج_جب_GP_عينة": "george.gp.GP.sample",
    "جورج_جب_GP_عينة_كونديتيونال": "george.gp.GP.sample_conditional",
    "جورج_جب_GP_كومبوت": "george.gp.GP.compute",
    "جورج_جب_GP_لنليكيليهود": "george.gp.GP.lnlikelihood",
    "جورج_جب_GP_نل": "george.gp.GP.nll",
    "جورج_سولفيرس_باسيك_باسيك_سولفير": "george.solvers.basic.BasicSolver",
    "جورج_سولفيرس_باسيك_باسيك_سولفير_ابلي_سقرت": "george.solvers.basic.BasicSolver.apply_sqrt",
    "جورج_سولفيرس_باسيك_باسيك_سولفير_ابلي_ينفيرس": "george.solvers.basic.BasicSolver.apply_inverse",
    "جورج_سولفيرس_باسيك_باسيك_سولفير_جلب_ينفيرس": "george.solvers.basic.BasicSolver.get_inverse",
    "جورج_سولفيرس_باسيك_باسيك_سولفير_دوت_سولف": "george.solvers.basic.BasicSolver.dot_solve",
    "جورج_سولفيرس_باسيك_باسيك_سولفير_كومبوت": "george.solvers.basic.BasicSolver.compute",
    "جورج_سولفيرس_تريفيال_تريفيال_سولفير": "george.solvers.trivial.TrivialSolver",
    "جورج_سولفيرس_تريفيال_تريفيال_سولفير_ابلي_سقرت": "george.solvers.trivial.TrivialSolver.apply_sqrt",
    "جورج_سولفيرس_تريفيال_تريفيال_سولفير_ابلي_ينفيرس": "george.solvers.trivial.TrivialSolver.apply_inverse",
    "جورج_سولفيرس_تريفيال_تريفيال_سولفير_دوت_سولف": "george.solvers.trivial.TrivialSolver.dot_solve",
    "جورج_سولفيرس_تريفيال_تريفيال_سولفير_كومبوت": "george.solvers.trivial.TrivialSolver.compute",
    "جورج_سولفيرس_هودلر_HODLR_سولفير": "george.solvers.hodlr.HODLRSolver",
    "جورج_سولفيرس_هودلر_HODLR_سولفير_ابلي_سقرت": "george.solvers.hodlr.HODLRSolver.apply_sqrt",
    "جورج_سولفيرس_هودلر_HODLR_سولفير_ابلي_ينفيرس": "george.solvers.hodlr.HODLRSolver.apply_inverse",
    "جورج_سولفيرس_هودلر_HODLR_سولفير_جلب_ينفيرس": "george.solvers.hodlr.HODLRSolver.get_inverse",
    "جورج_سولفيرس_هودلر_HODLR_سولفير_دوت_سولف": "george.solvers.hodlr.HODLRSolver.dot_solve",
    "جورج_سولفيرس_هودلر_HODLR_سولفير_كومبوت": "george.solvers.hodlr.HODLRSolver.compute",
    "جورج_كيرنيل_ينتيرفاك_كيرنيل_ينتيرفاك": "george.kernel_interface.KernelInterface",
    "جورج_كيرنيل_ينتيرفاك_كيرنيل_ينتيرفاك_جرادينت_جينيرال": "george.kernel_interface.KernelInterface.gradient_general",
    "جورج_كيرنيل_ينتيرفاك_كيرنيل_ينتيرفاك_جرادينت_متماثل": "george.kernel_interface.KernelInterface.gradient_symmetric",
    "جورج_كيرنيل_ينتيرفاك_كيرنيل_ينتيرفاك_قيمة_جينيرال": "george.kernel_interface.KernelInterface.value_general",
    "جورج_كيرنيل_ينتيرفاك_كيرنيل_ينتيرفاك_قيمة_دياجونال": "george.kernel_interface.KernelInterface.value_diagonal",
    "جورج_كيرنيل_ينتيرفاك_كيرنيل_ينتيرفاك_قيمة_متماثل": "george.kernel_interface.KernelInterface.value_symmetric",
    "جورج_كيرنيل_ينتيرفاك_كيرنيل_ينتيرفاك_كس_1_جرادينت_جينيرال": "george.kernel_interface.KernelInterface.x1_gradient_general",
    "جورج_كيرنيل_ينتيرفاك_كيرنيل_ينتيرفاك_كس_2_جرادينت_جينيرال": "george.kernel_interface.KernelInterface.x2_gradient_general",
    "جورج_كيرنيلس_أساس_دوت_ضرب_كيرنيل": "george.kernels.BaseDotProductKernel",
    "جورج_كيرنيلس_أساس_راتيونال_كوادراتيك_كيرنيل": "george.kernels.BaseRationalQuadraticKernel",
    "جورج_كيرنيلس_أساس_كثير_حدود_كيرنيل": "george.kernels.BasePolynomialKernel",
    "جورج_كيرنيلس_أساس_كوسين_كيرنيل": "george.kernels.BaseCosineKernel",
    "جورج_كيرنيلس_أساس_كونستانت_كيرنيل": "george.kernels.BaseConstantKernel",
    "جورج_كيرنيلس_أساس_لوكال_جاوسيان_كيرنيل": "george.kernels.BaseLocalGaussianKernel",
    "جورج_كيرنيلس_أساس_لينير_كيرنيل": "george.kernels.BaseLinearKernel",
    "جورج_كيرنيلس_أساس_ماتيرن_32_كيرنيل": "george.kernels.BaseMatern32Kernel",
    "جورج_كيرنيلس_أساس_ماتيرن_52_كيرنيل": "george.kernels.BaseMatern52Kernel",
    "جورج_كيرنيلس_أساس_يكسب_سكواريد_كيرنيل": "george.kernels.BaseExpSquaredKernel",
    "جورج_كيرنيلس_أساس_يكسب_سين_2_كيرنيل": "george.kernels.BaseExpSine2Kernel",
    "جورج_كيرنيلس_أساس_يكسب_كيرنيل": "george.kernels.BaseExpKernel",
    "جورج_كيرنيلس_أساس_يمبتي_كيرنيل": "george.kernels.BaseEmptyKernel",
    "جورج_كيرنيلس_دوت_ضرب_كيرنيل": "george.kernels.DotProductKernel",
    "جورج_كيرنيلس_راتيونال_كوادراتيك_كيرنيل": "george.kernels.RationalQuadraticKernel",
    "جورج_كيرنيلس_ضرب": "george.kernels.Product",
    "جورج_كيرنيلس_كثير_حدود_كيرنيل": "george.kernels.PolynomialKernel",
    "جورج_كيرنيلس_كوسين_كيرنيل": "george.kernels.CosineKernel",
    "جورج_كيرنيلس_كونستانت_كيرنيل": "george.kernels.ConstantKernel",
    "جورج_كيرنيلس_كيرنيل": "george.kernels.Kernel",
    "جورج_كيرنيلس_كيرنيل_تيست_جرادينت": "george.kernels.Kernel.test_gradient",
    "جورج_كيرنيلس_كيرنيل_تيست_كس_1_جرادينت": "george.kernels.Kernel.test_x1_gradient",
    "جورج_كيرنيلس_كيرنيل_تيست_كس_2_جرادينت": "george.kernels.Kernel.test_x2_gradient",
    "جورج_كيرنيلس_كيرنيل_جلب_جرادينت": "george.kernels.Kernel.get_gradient",
    "جورج_كيرنيلس_كيرنيل_جلب_قيمة": "george.kernels.Kernel.get_value",
    "جورج_كيرنيلس_كيرنيل_جلب_كس_1_جرادينت": "george.kernels.Kernel.get_x1_gradient",
    "جورج_كيرنيلس_كيرنيل_جلب_كس_2_جرادينت": "george.kernels.Kernel.get_x2_gradient",
    "جورج_كيرنيلس_لوكال_جاوسيان_كيرنيل": "george.kernels.LocalGaussianKernel",
    "جورج_كيرنيلس_لينير_كيرنيل": "george.kernels.LinearKernel",
    "جورج_كيرنيلس_ماتيرن_32_كيرنيل": "george.kernels.Matern32Kernel",
    "جورج_كيرنيلس_ماتيرن_52_كيرنيل": "george.kernels.Matern52Kernel",
    "جورج_كيرنيلس_مجموع": "george.kernels.Sum",
    "جورج_كيرنيلس_يكسب_سكواريد_كيرنيل": "george.kernels.ExpSquaredKernel",
    "جورج_كيرنيلس_يكسب_سين_2_كيرنيل": "george.kernels.ExpSine2Kernel",
    "جورج_كيرنيلس_يكسب_كيرنيل": "george.kernels.ExpKernel",
    "جورج_كيرنيلس_يمبتي_كيرنيل": "george.kernels.EmptyKernel",
    "جورج_موديلينج_كالابل_موديل": "george.modeling.CallableModel",
    "جورج_موديلينج_كالابل_موديل_جلب_قيمة": "george.modeling.CallableModel.get_value",
    "جورج_موديلينج_كالابل_موديل_كومبوت_جرادينت": "george.modeling.CallableModel.compute_gradient",
    "جورج_موديلينج_كونستانت_موديل": "george.modeling.ConstantModel",
    "جورج_موديلينج_كونستانت_موديل_جلب_قيمة": "george.modeling.ConstantModel.get_value",
    "جورج_موديلينج_كونستانت_موديل_كومبوت_جرادينت": "george.modeling.ConstantModel.compute_gradient",
    "جورج_موديلينج_موديل": "george.modeling.Model",
    "جورج_موديلينج_موديل_باراميتير_رتّب": "george.modeling.Model.parameter_sort",
    "جورج_موديلينج_موديل_تشيك_باراميتير_فيكتور": "george.modeling.Model.check_parameter_vector",
    "جورج_موديلينج_موديل_ثاو_باراميتير": "george.modeling.Model.thaw_parameter",
    "جورج_موديلينج_موديل_ثاو_كل_باراميتيرس": "george.modeling.Model.thaw_all_parameters",
    "جورج_موديلينج_موديل_جلب_باراميتير": "george.modeling.Model.get_parameter",
    "جورج_موديلينج_موديل_جلب_باراميتير_باوندس": "george.modeling.Model.get_parameter_bounds",
    "جورج_موديلينج_موديل_جلب_باراميتير_فيكتور": "george.modeling.Model.get_parameter_vector",
    "جورج_موديلينج_موديل_جلب_باراميتير_قاموس": "george.modeling.Model.get_parameter_dict",
    "جورج_موديلينج_موديل_جلب_باراميتير_ناميس": "george.modeling.Model.get_parameter_names",
    "جورج_موديلينج_موديل_جلب_جرادينت": "george.modeling.Model.get_gradient",
    "جورج_موديلينج_موديل_جلب_قيمة": "george.modeling.Model.get_value",
    "جورج_موديلينج_موديل_سجل_بريور": "george.modeling.Model.log_prior",
    "جورج_موديلينج_موديل_ضبط": "george.modeling.ModelSet",
    "جورج_موديلينج_موديل_ضبط_باراميتير": "george.modeling.Model.set_parameter",
    "جورج_موديلينج_موديل_ضبط_باراميتير_فيكتور": "george.modeling.Model.set_parameter_vector",
    "جورج_موديلينج_موديل_ضبط_ثاو_باراميتير": "george.modeling.ModelSet.thaw_parameter",
    "جورج_موديلينج_موديل_ضبط_ثاو_كل_باراميتيرس": "george.modeling.ModelSet.thaw_all_parameters",
    "جورج_موديلينج_موديل_ضبط_جلب_باراميتير": "george.modeling.ModelSet.get_parameter",
    "جورج_موديلينج_موديل_ضبط_سجل_بريور": "george.modeling.ModelSet.log_prior",
    "جورج_موديلينج_موديل_ضبط_ضبط_باراميتير": "george.modeling.ModelSet.set_parameter",
    "جورج_موديلينج_موديل_ضبط_فريز_باراميتير": "george.modeling.ModelSet.freeze_parameter",
    "جورج_موديلينج_موديل_ضبط_فريز_كل_باراميتيرس": "george.modeling.ModelSet.freeze_all_parameters",
    "جورج_موديلينج_موديل_فريز_باراميتير": "george.modeling.Model.freeze_parameter",
    "جورج_موديلينج_موديل_فريز_كل_باراميتيرس": "george.modeling.Model.freeze_all_parameters",
    "جورج_موديلينج_موديل_كومبوت_جرادينت": "george.modeling.Model.compute_gradient",
    "جورج_ميتريكس_سوبسباك": "george.metrics.Subspace",
    "جورج_ميتريكس_متري": "george.metrics.Metric",
    "جورج_ميتريكس_متري_إلى_ماتريكس": "george.metrics.Metric.to_matrix",
    "جورج_وتيلس_تشيك_جرادينت": "george.utils.check_gradient",
    "جورج_وتيلس_مولتيفاريات_جاوسيان_سامبليس": "george.utils.multivariate_gaussian_samples",
    "جورج_وتيلس_ند_رتّب_سامبليس": "george.utils.nd_sort_samples",
    "جورج_وتيلس_نوميريكال_جرادينت": "george.utils.numerical_gradient",
}

GEORGE_CONSTS = {
    "جورج_جب_TINY": "george.gp.TINY",
    "جورج_جيورج_فيرسيون_TYPE_تشيكينج": "george.george_version.TYPE_CHECKING",
}

IMPORT_MODULES = ['george', 'george.george_version', 'george.gp', 'george.kernel_interface', 'george.kernels', 'george.metrics', 'george.modeling', 'george.solvers.basic', 'george.solvers.hodlr', 'george.solvers.trivial', 'george.utils']
IMPORT_CHECK = r"(?<![\w.])(?:george)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GEORGE_HELP = [
    "# george - مكتبة george للغة APL",
]

_GEORGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _george_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GEORGE_CONSTS:
        return GEORGE_CONSTS[word]
    if word in GEORGE_FUNCS:
        return GEORGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GEORGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GEORGE_TOKEN.sub(_george_replace, text)
