from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, min_length=2, label='Your Name')
    email = forms.EmailField(label='Your Email')
    message = forms.CharField(widget=forms.Textarea, max_length=2000, 
                              min_length=10, label='Your Message')
    
    