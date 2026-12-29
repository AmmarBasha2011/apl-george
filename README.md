Last updated: 2026-12-21

# مكتبة george للغة APL

مكتبة george للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `george`.

## التثبيت

```
عمار مكتبة تحميل george
```

أو من داخل مشروعك:

```apl
استورد george
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `george`، فلازم تكون متسطبة:

```
pip install george
```

## الكلمات اللي بتضيفها

**119 عنصراً عربياً** (الدوال: 117، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جورج_جب_GP` | `george.gp.GP` | دالة |
| `جورج_جب_GP_ابلي_ينفيرس` | `george.gp.GP.apply_inverse` | دالة |
| `جورج_جب_GP_بارس_سامبليس` | `george.gp.GP.parse_samples` | دالة |
| `جورج_جب_GP_بريديكت` | `george.gp.GP.predict` | دالة |
| `جورج_جب_GP_جراد_سجل_ليكيليهود` | `george.gp.GP.grad_log_likelihood` | دالة |
| `جورج_جب_GP_جراد_لنليكيليهود` | `george.gp.GP.grad_lnlikelihood` | دالة |
| `جورج_جب_GP_جراد_نل` | `george.gp.GP.grad_nll` | دالة |
| `جورج_جب_GP_جلب_جرادينت` | `george.gp.GP.get_gradient` | دالة |
| `جورج_جب_GP_جلب_قيمة` | `george.gp.GP.get_value` | دالة |
| `جورج_جب_GP_جلب_ماتريكس` | `george.gp.GP.get_matrix` | دالة |
| `جورج_جب_GP_ريكومبوت` | `george.gp.GP.recompute` | دالة |
| `جورج_جب_GP_سجل_ليكيليهود` | `george.gp.GP.log_likelihood` | دالة |
| `جورج_جب_GP_عينة` | `george.gp.GP.sample` | دالة |
| `جورج_جب_GP_عينة_كونديتيونال` | `george.gp.GP.sample_conditional` | دالة |
| `جورج_جب_GP_كومبوت` | `george.gp.GP.compute` | دالة |
| `جورج_جب_GP_لنليكيليهود` | `george.gp.GP.lnlikelihood` | دالة |
| `جورج_جب_GP_نل` | `george.gp.GP.nll` | دالة |
| `جورج_سولفيرس_باسيك_باسيك_سولفير` | `george.solvers.basic.BasicSolver` | دالة |
| `جورج_سولفيرس_باسيك_باسيك_سولفير_ابلي_سقرت` | `george.solvers.basic.BasicSolver.apply_sqrt` | دالة |
| `جورج_سولفيرس_باسيك_باسيك_سولفير_ابلي_ينفيرس` | `george.solvers.basic.BasicSolver.apply_inverse` | دالة |
| `جورج_سولفيرس_باسيك_باسيك_سولفير_جلب_ينفيرس` | `george.solvers.basic.BasicSolver.get_inverse` | دالة |
| `جورج_سولفيرس_باسيك_باسيك_سولفير_دوت_سولف` | `george.solvers.basic.BasicSolver.dot_solve` | دالة |
| `جورج_سولفيرس_باسيك_باسيك_سولفير_كومبوت` | `george.solvers.basic.BasicSolver.compute` | دالة |
| `جورج_سولفيرس_تريفيال_تريفيال_سولفير` | `george.solvers.trivial.TrivialSolver` | دالة |
| `جورج_سولفيرس_تريفيال_تريفيال_سولفير_ابلي_سقرت` | `george.solvers.trivial.TrivialSolver.apply_sqrt` | دالة |
| `جورج_سولفيرس_تريفيال_تريفيال_سولفير_ابلي_ينفيرس` | `george.solvers.trivial.TrivialSolver.apply_inverse` | دالة |
| `جورج_سولفيرس_تريفيال_تريفيال_سولفير_دوت_سولف` | `george.solvers.trivial.TrivialSolver.dot_solve` | دالة |
| `جورج_سولفيرس_تريفيال_تريفيال_سولفير_كومبوت` | `george.solvers.trivial.TrivialSolver.compute` | دالة |
| `جورج_سولفيرس_هودلر_HODLR_سولفير` | `george.solvers.hodlr.HODLRSolver` | دالة |
| `جورج_سولفيرس_هودلر_HODLR_سولفير_ابلي_سقرت` | `george.solvers.hodlr.HODLRSolver.apply_sqrt` | دالة |
| `جورج_سولفيرس_هودلر_HODLR_سولفير_ابلي_ينفيرس` | `george.solvers.hodlr.HODLRSolver.apply_inverse` | دالة |
| `جورج_سولفيرس_هودلر_HODLR_سولفير_جلب_ينفيرس` | `george.solvers.hodlr.HODLRSolver.get_inverse` | دالة |
| `جورج_سولفيرس_هودلر_HODLR_سولفير_دوت_سولف` | `george.solvers.hodlr.HODLRSolver.dot_solve` | دالة |
| `جورج_سولفيرس_هودلر_HODLR_سولفير_كومبوت` | `george.solvers.hodlr.HODLRSolver.compute` | دالة |
| `جورج_كيرنيل_ينتيرفاك_كيرنيل_ينتيرفاك` | `george.kernel_interface.KernelInterface` | دالة |
| `جورج_كيرنيل_ينتيرفاك_كيرنيل_ينتيرفاك_جرادينت_جينيرال` | `george.kernel_interface.KernelInterface.gradient_general` | دالة |
| `جورج_كيرنيل_ينتيرفاك_كيرنيل_ينتيرفاك_جرادينت_متماثل` | `george.kernel_interface.KernelInterface.gradient_symmetric` | دالة |
| `جورج_كيرنيل_ينتيرفاك_كيرنيل_ينتيرفاك_قيمة_جينيرال` | `george.kernel_interface.KernelInterface.value_general` | دالة |
| `جورج_كيرنيل_ينتيرفاك_كيرنيل_ينتيرفاك_قيمة_دياجونال` | `george.kernel_interface.KernelInterface.value_diagonal` | دالة |
| `جورج_كيرنيل_ينتيرفاك_كيرنيل_ينتيرفاك_قيمة_متماثل` | `george.kernel_interface.KernelInterface.value_symmetric` | دالة |
| `جورج_كيرنيل_ينتيرفاك_كيرنيل_ينتيرفاك_كس_1_جرادينت_جينيرال` | `george.kernel_interface.KernelInterface.x1_gradient_general` | دالة |
| `جورج_كيرنيل_ينتيرفاك_كيرنيل_ينتيرفاك_كس_2_جرادينت_جينيرال` | `george.kernel_interface.KernelInterface.x2_gradient_general` | دالة |
| `جورج_كيرنيلس_أساس_دوت_ضرب_كيرنيل` | `george.kernels.BaseDotProductKernel` | دالة |
| `جورج_كيرنيلس_أساس_راتيونال_كوادراتيك_كيرنيل` | `george.kernels.BaseRationalQuadraticKernel` | دالة |
| `جورج_كيرنيلس_أساس_كثير_حدود_كيرنيل` | `george.kernels.BasePolynomialKernel` | دالة |
| `جورج_كيرنيلس_أساس_كوسين_كيرنيل` | `george.kernels.BaseCosineKernel` | دالة |
| `جورج_كيرنيلس_أساس_كونستانت_كيرنيل` | `george.kernels.BaseConstantKernel` | دالة |
| `جورج_كيرنيلس_أساس_لوكال_جاوسيان_كيرنيل` | `george.kernels.BaseLocalGaussianKernel` | دالة |
| `جورج_كيرنيلس_أساس_لينير_كيرنيل` | `george.kernels.BaseLinearKernel` | دالة |
| `جورج_كيرنيلس_أساس_ماتيرن_32_كيرنيل` | `george.kernels.BaseMatern32Kernel` | دالة |
| `جورج_كيرنيلس_أساس_ماتيرن_52_كيرنيل` | `george.kernels.BaseMatern52Kernel` | دالة |
| `جورج_كيرنيلس_أساس_يكسب_سكواريد_كيرنيل` | `george.kernels.BaseExpSquaredKernel` | دالة |
| `جورج_كيرنيلس_أساس_يكسب_سين_2_كيرنيل` | `george.kernels.BaseExpSine2Kernel` | دالة |
| `جورج_كيرنيلس_أساس_يكسب_كيرنيل` | `george.kernels.BaseExpKernel` | دالة |
| `جورج_كيرنيلس_أساس_يمبتي_كيرنيل` | `george.kernels.BaseEmptyKernel` | دالة |
| `جورج_كيرنيلس_دوت_ضرب_كيرنيل` | `george.kernels.DotProductKernel` | دالة |
| `جورج_كيرنيلس_راتيونال_كوادراتيك_كيرنيل` | `george.kernels.RationalQuadraticKernel` | دالة |
| `جورج_كيرنيلس_ضرب` | `george.kernels.Product` | دالة |
| `جورج_كيرنيلس_كثير_حدود_كيرنيل` | `george.kernels.PolynomialKernel` | دالة |
| `جورج_كيرنيلس_كوسين_كيرنيل` | `george.kernels.CosineKernel` | دالة |
| `جورج_كيرنيلس_كونستانت_كيرنيل` | `george.kernels.ConstantKernel` | دالة |
| `جورج_كيرنيلس_كيرنيل` | `george.kernels.Kernel` | دالة |
| `جورج_كيرنيلس_كيرنيل_تيست_جرادينت` | `george.kernels.Kernel.test_gradient` | دالة |
| `جورج_كيرنيلس_كيرنيل_تيست_كس_1_جرادينت` | `george.kernels.Kernel.test_x1_gradient` | دالة |
| `جورج_كيرنيلس_كيرنيل_تيست_كس_2_جرادينت` | `george.kernels.Kernel.test_x2_gradient` | دالة |
| `جورج_كيرنيلس_كيرنيل_جلب_جرادينت` | `george.kernels.Kernel.get_gradient` | دالة |
| `جورج_كيرنيلس_كيرنيل_جلب_قيمة` | `george.kernels.Kernel.get_value` | دالة |
| `جورج_كيرنيلس_كيرنيل_جلب_كس_1_جرادينت` | `george.kernels.Kernel.get_x1_gradient` | دالة |
| `جورج_كيرنيلس_كيرنيل_جلب_كس_2_جرادينت` | `george.kernels.Kernel.get_x2_gradient` | دالة |
| `جورج_كيرنيلس_لوكال_جاوسيان_كيرنيل` | `george.kernels.LocalGaussianKernel` | دالة |
| `جورج_كيرنيلس_لينير_كيرنيل` | `george.kernels.LinearKernel` | دالة |
| `جورج_كيرنيلس_ماتيرن_32_كيرنيل` | `george.kernels.Matern32Kernel` | دالة |
| `جورج_كيرنيلس_ماتيرن_52_كيرنيل` | `george.kernels.Matern52Kernel` | دالة |
| `جورج_كيرنيلس_مجموع` | `george.kernels.Sum` | دالة |
| `جورج_كيرنيلس_يكسب_سكواريد_كيرنيل` | `george.kernels.ExpSquaredKernel` | دالة |
| `جورج_كيرنيلس_يكسب_سين_2_كيرنيل` | `george.kernels.ExpSine2Kernel` | دالة |
| `جورج_كيرنيلس_يكسب_كيرنيل` | `george.kernels.ExpKernel` | دالة |
| `جورج_كيرنيلس_يمبتي_كيرنيل` | `george.kernels.EmptyKernel` | دالة |
| `جورج_موديلينج_كالابل_موديل` | `george.modeling.CallableModel` | دالة |
| `جورج_موديلينج_كالابل_موديل_جلب_قيمة` | `george.modeling.CallableModel.get_value` | دالة |
| `جورج_موديلينج_كالابل_موديل_كومبوت_جرادينت` | `george.modeling.CallableModel.compute_gradient` | دالة |
| `جورج_موديلينج_كونستانت_موديل` | `george.modeling.ConstantModel` | دالة |
| `جورج_موديلينج_كونستانت_موديل_جلب_قيمة` | `george.modeling.ConstantModel.get_value` | دالة |
| `جورج_موديلينج_كونستانت_موديل_كومبوت_جرادينت` | `george.modeling.ConstantModel.compute_gradient` | دالة |
| `جورج_موديلينج_موديل` | `george.modeling.Model` | دالة |
| `جورج_موديلينج_موديل_باراميتير_رتّب` | `george.modeling.Model.parameter_sort` | دالة |
| `جورج_موديلينج_موديل_تشيك_باراميتير_فيكتور` | `george.modeling.Model.check_parameter_vector` | دالة |
| `جورج_موديلينج_موديل_ثاو_باراميتير` | `george.modeling.Model.thaw_parameter` | دالة |
| `جورج_موديلينج_موديل_ثاو_كل_باراميتيرس` | `george.modeling.Model.thaw_all_parameters` | دالة |
| `جورج_موديلينج_موديل_جلب_باراميتير` | `george.modeling.Model.get_parameter` | دالة |
| `جورج_موديلينج_موديل_جلب_باراميتير_باوندس` | `george.modeling.Model.get_parameter_bounds` | دالة |
| `جورج_موديلينج_موديل_جلب_باراميتير_فيكتور` | `george.modeling.Model.get_parameter_vector` | دالة |
| `جورج_موديلينج_موديل_جلب_باراميتير_قاموس` | `george.modeling.Model.get_parameter_dict` | دالة |
| `جورج_موديلينج_موديل_جلب_باراميتير_ناميس` | `george.modeling.Model.get_parameter_names` | دالة |
| `جورج_موديلينج_موديل_جلب_جرادينت` | `george.modeling.Model.get_gradient` | دالة |
| `جورج_موديلينج_موديل_جلب_قيمة` | `george.modeling.Model.get_value` | دالة |
| `جورج_موديلينج_موديل_سجل_بريور` | `george.modeling.Model.log_prior` | دالة |
| `جورج_موديلينج_موديل_ضبط` | `george.modeling.ModelSet` | دالة |
| `جورج_موديلينج_موديل_ضبط_باراميتير` | `george.modeling.Model.set_parameter` | دالة |
| `جورج_موديلينج_موديل_ضبط_باراميتير_فيكتور` | `george.modeling.Model.set_parameter_vector` | دالة |
| `جورج_موديلينج_موديل_ضبط_ثاو_باراميتير` | `george.modeling.ModelSet.thaw_parameter` | دالة |
| `جورج_موديلينج_موديل_ضبط_ثاو_كل_باراميتيرس` | `george.modeling.ModelSet.thaw_all_parameters` | دالة |
| `جورج_موديلينج_موديل_ضبط_جلب_باراميتير` | `george.modeling.ModelSet.get_parameter` | دالة |
| `جورج_موديلينج_موديل_ضبط_سجل_بريور` | `george.modeling.ModelSet.log_prior` | دالة |
| `جورج_موديلينج_موديل_ضبط_ضبط_باراميتير` | `george.modeling.ModelSet.set_parameter` | دالة |
| `جورج_موديلينج_موديل_ضبط_فريز_باراميتير` | `george.modeling.ModelSet.freeze_parameter` | دالة |
| `جورج_موديلينج_موديل_ضبط_فريز_كل_باراميتيرس` | `george.modeling.ModelSet.freeze_all_parameters` | دالة |
| `جورج_موديلينج_موديل_فريز_باراميتير` | `george.modeling.Model.freeze_parameter` | دالة |
| `جورج_موديلينج_موديل_فريز_كل_باراميتيرس` | `george.modeling.Model.freeze_all_parameters` | دالة |
| `جورج_موديلينج_موديل_كومبوت_جرادينت` | `george.modeling.Model.compute_gradient` | دالة |
| `جورج_ميتريكس_سوبسباك` | `george.metrics.Subspace` | دالة |
| `جورج_ميتريكس_متري` | `george.metrics.Metric` | دالة |
| `جورج_ميتريكس_متري_إلى_ماتريكس` | `george.metrics.Metric.to_matrix` | دالة |
| `جورج_وتيلس_تشيك_جرادينت` | `george.utils.check_gradient` | دالة |
| `جورج_وتيلس_مولتيفاريات_جاوسيان_سامبليس` | `george.utils.multivariate_gaussian_samples` | دالة |
| `جورج_وتيلس_ند_رتّب_سامبليس` | `george.utils.nd_sort_samples` | دالة |
| `جورج_وتيلس_نوميريكال_جرادينت` | `george.utils.numerical_gradient` | دالة |
| `جورج_جب_TINY` | `george.gp.TINY` | ثابت |
| `جورج_جيورج_فيرسيون_TYPE_تشيكينج` | `george.george_version.TYPE_CHECKING` | ثابت |
