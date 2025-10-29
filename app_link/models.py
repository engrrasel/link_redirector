from django.db import models

class RedirectLink(models.Model):
    # স্টোর করার সময় আমরা from_path-কে normalized (leading slash সহ) রাখব
    from_path = models.CharField(
        max_length=255,
        unique=True,
        help_text="যে Path থেকে রিডাইরেক্ট হবে "
    )
    to_url = models.URLField(help_text="যে URL এ রিডাইরেক্ট হবে (উদাহরণ: https://facebook.com)")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.from_path} → {self.to_url}"
