from django import forms
from .models import Route, Note

class RouteForm(forms.ModelForm):
    class Meta:
        model = Route
        fields = ['name', 'start_point', 'end_point', 'is_favorite']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'E.g., Work Commute'
            }),
            'start_point': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'E.g., Jomo Kenyatta International Airport (NBO)'
            }),
            'end_point': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'E.g., Westlands, Nairobi'
            }),
            'is_favorite': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }

class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['title', 'content', 'is_important']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Note title'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Note content...'
            }),
            'is_important': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }