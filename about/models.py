from django.db import models


class AboutPage(models.Model):
    """Singleton content block for the About page and the homepage teaser."""

    eyebrow = models.CharField(max_length=100, default="The Biography")
    heading = models.CharField(max_length=150, default="A Visionary in Maritime Education")
    intro = models.TextField(blank=True, help_text="Paragraph shown under the About page heading.")
    quote = models.TextField(blank=True, help_text="Pull-quote banner shown on the About page.")

    home_teaser = models.TextField(
        blank=True,
        help_text="Shown in the homepage 'About' section. Separate paragraphs with a blank line.",
    )

    profile_image = models.ImageField(upload_to="about/", blank=True, null=True)
    resume = models.FileField(upload_to="about/resume/", blank=True, null=True)

    class Meta:
        verbose_name = "About Page"
        verbose_name_plural = "About Page"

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


class AboutSection(models.Model):
    """One heading + body block in the About page's career narrative."""

    about = models.ForeignKey(AboutPage, related_name="sections", on_delete=models.CASCADE)
    heading = models.CharField(max_length=150)
    body = models.TextField(help_text="Separate paragraphs with a blank line.")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.heading
