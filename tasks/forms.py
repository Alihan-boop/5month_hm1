from django import forms
from django.core.exceptions import ValidationError
from django.utils import timezone
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'done', 'due_date']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter task title',
                'required': True
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter task description (optional)'
            }),
            'done': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
            'due_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            })
        }

    def clean_title(self):
        title = self.cleaned_data.get('title')
        if not title or not title.strip():
            raise ValidationError('Title cannot be empty.')
        return title.strip()

    def clean(self):
        cleaned_data = super().clean()
        due_date = cleaned_data.get('due_date')
        done = cleaned_data.get('done')

        if due_date and not done and due_date < timezone.now().date():
            raise ValidationError('Due date cannot be in the past for incomplete tasks.')

        return cleaned_data