from django.db import models


class SiteSettings(models.Model):
    """Singleton holding the site-wide info the Navbar/Footer/Contact page need."""

    site_name = models.CharField(
        max_length=100, default="Edgar Nii Kpakpo", help_text="Short brand name shown in the navbar."
    )
    full_name = models.CharField(
        max_length=150,
        default="Edgar Nii Kpakpo Addo",
        help_text="Full name shown in the footer copyright line.",
    )
    logo = models.ImageField(upload_to="site/", blank=True, null=True)

    email = models.EmailField(blank=True)
    address = models.CharField(max_length=200, blank=True, help_text="e.g. Accra, Ghana")

    facebook_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True, help_text="X (Twitter) profile URL.")
    instagram_url = models.URLField(blank=True)
    tiktok_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)

    copyright_text = models.CharField(
        max_length=200, blank=True, default="All Rights Reserved."
    )

    cta_heading = models.CharField(max_length=150, default="Join the Vision")
    cta_text = models.TextField(
        blank=True,
        default="Let's connect and explore opportunities for collaboration, growth, "
        "and transforming Ghana's technical education landscape together.",
    )
    cta_button_text = models.CharField(max_length=50, default="Get In Touch")
    cta_button_link = models.CharField(max_length=200, default="/contact")

    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return self.site_name

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        pass

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class HeroSlide(models.Model):
    """One full-bleed slide of the homepage hero carousel.

    Slides are shown edge-to-edge with the image as a background and the
    text/button overlaid on top, so editors just manage content/order and
    upload an image from the admin.
    """

    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    button_text = models.CharField(max_length=50, blank=True, default="Learn More")
    button_link = models.CharField(max_length=200, blank=True, default="/about")
    image = models.ImageField(upload_to="hero_slides/")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class ExpertiseArea(models.Model):
    """One card in the homepage 'Areas of Expertise' section."""

    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(
        max_length=50,
        default="school",
        help_text="Material Symbols icon name, e.g. 'school', 'engineering', 'anchor'.",
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Expertise Area"
        verbose_name_plural = "Areas of Expertise"

    def __str__(self):
        return self.title
