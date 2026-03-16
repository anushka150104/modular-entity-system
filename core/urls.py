from django.contrib import admin
from django.urls import path
from django.views.generic.base import RedirectView

from core.apis.vendor_api import VendorAPI
from core.apis.product_api import ProductAPI
from core.apis.course_api import CourseAPI
from core.apis.certification_api import CertificationAPI

from core.apis.vendor_product_mapping_api import VendorProductMappingAPI
from core.apis.product_course_mapping_api import ProductCourseMappingAPI
from core.apis.course_certification_mapping_api import CourseCertificationMappingAPI


urlpatterns = [

    # DEFAULT LANDING PAGE
    path('', RedirectView.as_view(url='/admin/', permanent=False)),

    # ADMIN PANEL
    path('admin/', admin.site.urls),

    # APIs
    path('api/vendors/', VendorAPI.as_view()),
    path('api/products/', ProductAPI.as_view()),
    path('api/courses/', CourseAPI.as_view()),
    path('api/certifications/', CertificationAPI.as_view()),

    path('api/vendor-product/', VendorProductMappingAPI.as_view()),
    path('api/product-course/', ProductCourseMappingAPI.as_view()),
    path('api/course-certification/', CourseCertificationMappingAPI.as_view()),

]