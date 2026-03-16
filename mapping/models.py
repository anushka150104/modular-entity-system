from django.db import models
from django.core.exceptions import ValidationError

from common.models import BaseModel
from vendor.models import Vendor
from product.models import Product
from course.models import Course
from certification.models import Certification


class VendorProductMapping(BaseModel):

    vendor = models.ForeignKey(
        Vendor,
        on_delete=models.CASCADE,
        related_name="vendor_products"
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="product_vendors"
    )

    primary_mapping = models.BooleanField(default=False)

    class Meta:
        unique_together = ("vendor", "product")

    def clean(self):
        if self.primary_mapping:
            existing_primary = VendorProductMapping.objects.filter(
                vendor=self.vendor,
                primary_mapping=True
            ).exclude(id=self.id)

            if existing_primary.exists():
                raise ValidationError(
                    "This vendor already has a primary product mapping."
                )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.vendor} → {self.product}"


class ProductCourseMapping(BaseModel):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="product_courses"
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="course_products"
    )

    primary_mapping = models.BooleanField(default=False)

    class Meta:
        unique_together = ("product", "course")

    def clean(self):
        if self.primary_mapping:
            existing_primary = ProductCourseMapping.objects.filter(
                product=self.product,
                primary_mapping=True
            ).exclude(id=self.id)

            if existing_primary.exists():
                raise ValidationError(
                    "This product already has a primary course mapping."
                )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.product} → {self.course}"


class CourseCertificationMapping(BaseModel):

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="course_certifications"
    )

    certification = models.ForeignKey(
        Certification,
        on_delete=models.CASCADE,
        related_name="certification_courses"
    )

    primary_mapping = models.BooleanField(default=False)

    class Meta:
        unique_together = ("course", "certification")

    def clean(self):
        if self.primary_mapping:
            existing_primary = CourseCertificationMapping.objects.filter(
                course=self.course,
                primary_mapping=True
            ).exclude(id=self.id)

            if existing_primary.exists():
                raise ValidationError(
                    "This course already has a primary certification mapping."
                )
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.course} → {self.certification}"