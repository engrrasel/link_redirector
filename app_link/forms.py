from django import forms
from .models import RedirectLink

class RedirectLinkForm(forms.ModelForm):
    class Meta:
        model = RedirectLink
        fields = ['from_path', 'to_url']
        widgets = {
            'from_path': forms.TextInput(attrs={'placeholder': '/your-path'}),
            'to_url': forms.URLInput(attrs={'placeholder': 'https://example.com'}),
        }
