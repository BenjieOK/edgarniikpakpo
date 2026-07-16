from django.db import models


class PortfolioPage(models.Model):
    """Singleton content block for the Portfolio page's header and text sections."""

    eyebrow = models.CharField(max_length=100, default="Portfolio")
    heading = models.CharField(max_length=150, default="A Career of Impact")
    subtitle = models.CharField(
        max_length=250,
        blank=True,
        default="Blending academic excellence with hands-on industrial innovation.",
    )
    experience_intro = models.TextField(
        blank=True, help_text="Intro paragraph shown above the Signature Projects list."
    )

    publications_text = models.TextField(blank=True)
    publications_link_text = models.CharField(max_length=100, blank=True)
    publications_link = models.URLField(blank=True)

    memberships_text = models.TextField(blank=True)

    class Meta:
        verbose_name = "Portfolio Page"
        verbose_name_plural = "Portfolio Page"

    def __str__(self):
        return self.heading

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        pass

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class Highlight(models.Model):
    """One card in the Portfolio page's 'Key Highlights' section."""

    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(
        max_length=50,
        default="verified",
        help_text="Material Symbols icon name, e.g. 'verified', 'engineering', 'anchor'.",
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class Project(models.Model):
    """A signature project/engagement listed under Professional Experience."""

    STATUS_COMPLETED = "completed"
    STATUS_ONGOING = "ongoing"
    STATUS_CHOICES = [
        (STATUS_COMPLETED, "Completed"),
        (STATUS_ONGOING, "Ongoing"),
    ]

    title = models.CharField(max_length=150)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_ONGOING)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "-created_at"]

    def __str__(self):
        return self.title


class Education(models.Model):
    """One entry in the Portfolio page's 'Academic Journey' timeline."""

    degree = models.CharField(max_length=200)
    institution = models.CharField(max_length=200)
    details = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name_plural = "Education"

    def __str__(self):
        return f"{self.degree} — {self.institution}"
