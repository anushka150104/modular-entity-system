from django.contrib import admin
from .models import (
    VendorProductMapping,
    ProductCourseMapping,
    CourseCertificationMapping
)

admin.site.register(VendorProductMapping)
admin.site.register(ProductCourseMapping)
admin.site.register(CourseCertificationMapping)