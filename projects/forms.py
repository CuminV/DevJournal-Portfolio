from django import forms
from django.utils.translation import gettext as _

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, min_length=2, label=_('Your Name'))
    email = forms.EmailField(label=_('Your Email'))
    message = forms.CharField(widget=forms.Textarea, max_length=2000, 
                              min_length=10, label=_('Your Message'))
    
